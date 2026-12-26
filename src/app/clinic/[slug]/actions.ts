"use server";

import { db } from "@/db";
import { appointments, availability, availabilityOverrides, clinics, patients, subscriptions, followUps } from "@/db/schema";
import { eq, and, ne, count, inArray, lte, desc, max } from "drizzle-orm";
import { parseISO, getDay, format, addMinutes } from "date-fns";
import { getClinicTodayDate, CLINIC_TIMEZONE } from "@/lib/timezone";
import { toZonedTime } from "date-fns-tz";
import { sendNotification } from "@/lib/notifications";
import { getClinicAccessStatus } from "@/lib/subscription";


export async function getAvailableSlots(clinicId: string, dateStr: string) {
  try {
    // 1. Check for overrides (holidays/leaves)
    const override = await db
      .select()
      .from(availabilityOverrides)
      .where(
        and(
          eq(availabilityOverrides.clinicId, clinicId),
          eq(availabilityOverrides.date, dateStr)
        )
      )
      .limit(1);

    if (override.length && override[0].isClosed) {
      return { slots: [] };
    }

    // 2. Get ALL sessions for this day (supports breaks: e.g. 10am-1pm + 4pm-8pm)
    const dateObj = parseISO(dateStr);
    const dayOfWeek = getDay(dateObj); // 0 = Sunday

    const sessions = await db
      .select()
      .from(availability)
      .where(
        and(
          eq(availability.clinicId, clinicId),
          eq(availability.dayOfWeek, dayOfWeek)
        )
      );

    // If no schedule for this day, clinic is closed
    if (!sessions.length) {
      return { slots: [] };
    }

    // 3. Generate slots for each session window and merge them
    // Use the slotDurationMinutes from the first session (all sessions share same slot size)
    const slotDurationMinutes = sessions[0].slotDurationMinutes;
    const allSlots = new Set<string>();

    for (const session of sessions) {
      const [startH, startM] = session.startTime.split(":").map(Number);
      const [endH, endM] = session.endTime.split(":").map(Number);

      let current = new Date(dateObj);
      current.setHours(startH, startM, 0, 0);

      const end = new Date(dateObj);
      end.setHours(endH, endM, 0, 0);

      while (current < end) {
        allSlots.add(format(current, "HH:mm"));
        current = addMinutes(current, slotDurationMinutes);
      }
    }

    // Sort slots chronologically
    const slots = Array.from(allSlots).sort();

    // 4. Fetch existing appointments
    const existingAppts = await db
      .select({ appointmentTime: appointments.appointmentTime })
      .from(appointments)
      .where(
        and(
          eq(appointments.clinicId, clinicId),
          eq(appointments.appointmentDate, dateStr),
          ne(appointments.status, "cancelled")
        )
      );

    const bookedTimes = new Set(
      existingAppts.map((a) => (a.appointmentTime as string).slice(0, 5))
    );

    // 5. Filter out booked slots
    let availableSlots = slots.filter((slot) => !bookedTimes.has(slot));

    // 6. Filter out past slots if booking for today
    const todayStr = getClinicTodayDate();
    if (dateStr === todayStr) {
      const nowInClinic = toZonedTime(new Date(), CLINIC_TIMEZONE);
      const currentHour = nowInClinic.getHours();
      const currentMinute = nowInClinic.getMinutes();
      
      availableSlots = availableSlots.filter(slot => {
        const [h, m] = slot.split(":").map(Number);
        if (h > currentHour) return true;
        if (h === currentHour && m > currentMinute) return true;
        return false;
      });
    }

    return { slots: availableSlots };
  } catch (error) {
    console.error("Failed to get slots:", error);
    return { error: "Failed to load availability" };
  }
}

export async function createBooking(
  clinicId: string,
  dateStr: string,
  timeStr: string,
  patientName: string,
  patientPhone: string,
  patientEmail?: string,
  acquisitionSource?: string
) {
  try {
    // We wrap everything in a transaction to prevent race conditions during high-volume booking
    let finalAppointmentId: string | null = null;
    let finalPatientId: string | null = null;
    let finalTokenNumber: number = 1;
    let finalCancelToken: string = "";

    await db.transaction(async (tx) => {
      // 0. Find or create patient
      let patientId = null;
      const existingPatient = await tx
        .select({ id: patients.id })
        .from(patients)
        .where(
          and(
            eq(patients.clinicId, clinicId),
            eq(patients.phone, patientPhone)
          )
        )
        .limit(1);

      if (existingPatient.length > 0) {
        patientId = existingPatient[0].id;
      } else {
        // --- Subscription & 10-Patient Trial Limit Check ---
        const accessStatus = await getClinicAccessStatus(clinicId, tx);
        if (!accessStatus.hasAccess) {
          throw new Error("This clinic is currently not accepting new patient registrations online.");
        }

        const [newPatient] = await tx
          .insert(patients)
          .values({
            clinicId,
            name: patientName,
            phone: patientPhone,
          })
          .returning({ id: patients.id });
        patientId = newPatient.id;
      }
      
      finalPatientId = patientId;

      // --- 1 Active Appointment Restriction ---
      const activeAppts = await tx
        .select({ id: appointments.id })
        .from(appointments)
        .where(
          and(
            eq(appointments.clinicId, clinicId),
            eq(appointments.patientPhone, patientPhone),
            inArray(appointments.status, ["confirmed", "checked_in", "in_consultation"])
          )
        )
        .limit(1);

      if (activeAppts.length > 0) {
        throw new Error("You already have an active appointment. Please cancel it first to book a new one.");
      }
      // ----------------------------------------

      // ─── CHRONOLOGICAL TOKEN ASSIGNMENT ────────────────────────────────────
      // Tokens are assigned based on the slot's chronological position in the
      // day's schedule, NOT insertion order. This guarantees:
      //   Morning 10:00 AM = Token 1, Afternoon 2:00 PM = Token 5, etc.
      // regardless of which order patients book.

      // Get the clinic's schedule for this day to build ordered slot list
      const dateObjTx = parseISO(dateStr);
      const dayOfWeekTx = getDay(dateObjTx);

      const sessions = await tx
        .select()
        .from(availability)
        .where(and(eq(availability.clinicId, clinicId), eq(availability.dayOfWeek, dayOfWeekTx)));

      let chronologicalSlots: string[] = [];

      if (sessions.length > 0) {
        const slotDurationMinutes = sessions[0].slotDurationMinutes || 15;
        const allSlotsSet = new Set<string>();

        for (const session of sessions) {
          const [startH, startM] = session.startTime.split(":").map(Number);
          const [endH, endM] = session.endTime.split(":").map(Number);
          let current = new Date(dateObjTx);
          current.setHours(startH, startM, 0, 0);
          const end = new Date(dateObjTx);
          end.setHours(endH, endM, 0, 0);
          while (current < end) {
            allSlotsSet.add(format(current, "HH:mm"));
            current = addMinutes(current, slotDurationMinutes);
          }
        }
        chronologicalSlots = Array.from(allSlotsSet).sort();
      }

      // Find chronological index of the requested time slot
      const slotIndex = chronologicalSlots.indexOf(timeStr);

      let nextToken: number;

      if (slotIndex !== -1) {
        // Standard slot: token = 1-based chronological position
        nextToken = slotIndex + 1;
      } else {
        // Non-standard time (manual override, walk-in outside schedule):
        // Append after the highest existing token.
        const [maxTokenData] = await tx
          .select({ maxToken: max(appointments.tokenNumber) })
          .from(appointments)
          .where(and(eq(appointments.clinicId, clinicId), eq(appointments.appointmentDate, dateStr)));
        nextToken = (maxTokenData?.maxToken || 0) + 1;
      }
      const cancelToken = crypto.randomUUID();

      finalTokenNumber = nextToken;
      finalCancelToken = cancelToken;

      // Check if there is an existing appointment in this slot to prevent unique constraint failure
      const existingSlotAppt = await tx
        .select({ id: appointments.id, status: appointments.status })
        .from(appointments)
        .where(
          and(
            eq(appointments.clinicId, clinicId),
            eq(appointments.appointmentDate, dateStr),
            eq(appointments.appointmentTime, timeStr)
          )
        )
        .limit(1);

      if (existingSlotAppt.length > 0) {
        if (existingSlotAppt[0].status === "cancelled") {
          // Re-activate previously cancelled slot appointment
          const [updatedAppointment] = await tx
            .update(appointments)
            .set({
              patientId,
              patientName,
              patientPhone,
              patientEmail: patientEmail || null,
              status: "confirmed",
              tokenNumber: nextToken,
              cancelToken,
              acquisitionSource: acquisitionSource || null,
              checkInTime: null,
              consultationStartTime: null,
              consultationEndTime: null,
              notes: null,
              feeCollected: null,
              createdAt: new Date(),
            })
            .where(eq(appointments.id, existingSlotAppt[0].id))
            .returning({ id: appointments.id });

          finalAppointmentId = updatedAppointment.id;
        } else {
          throw new Error("This slot was just taken! Please select another time.");
        }
      } else {
        // Insert new appointment and return the ID
        const [newAppointment] = await tx.insert(appointments).values({
          clinicId,
          patientId,
          patientName,
          patientPhone,
          patientEmail: patientEmail || null,
          appointmentDate: dateStr,
          appointmentTime: timeStr,
          status: "confirmed",
          tokenNumber: nextToken,
          cancelToken,
          acquisitionSource: acquisitionSource || null,
        }).returning({ id: appointments.id });

        finalAppointmentId = newAppointment.id;
      }
    });

    if (!finalAppointmentId || !finalPatientId) {
      return { error: "Failed to generate appointment." };
    }

    // ─── P0: Link pending follow-up if one exists for this patient ────────────
    const todayStr = getClinicTodayDate();
    const [pendingFollowUp] = await db
      .select()
      .from(followUps)
      .where(
        and(
          eq(followUps.clinicId, clinicId),
          eq(followUps.patientId, finalPatientId),
          eq(followUps.status, "pending"),
          lte(followUps.dueDate, dateStr)
        )
      )
      .orderBy(desc(followUps.dueDate))
      .limit(1);

    if (pendingFollowUp) {
      await db
        .update(followUps)
        .set({ followUpAppointmentId: finalAppointmentId })
        .where(eq(followUps.id, pendingFollowUp.id));

      if (pendingFollowUp.isFree) {
        const freeFee = pendingFollowUp.feeOverride !== null && pendingFollowUp.feeOverride !== undefined
          ? pendingFollowUp.feeOverride
          : 0;
        await db
          .update(appointments)
          .set({
            feeCollected: freeFee,
            notes: "Auto-generated from Follow-up",
          })
          .where(eq(appointments.id, finalAppointmentId));
      } else {
        await db
          .update(appointments)
          .set({ notes: "Auto-generated from Follow-up" })
          .where(eq(appointments.id, finalAppointmentId));
      }
    }
    // ─── end P0 ──────────────────────────────────────────────────────────────

    // Fetch clinic details for the notification outside transaction
    const clinicRecord = await db.select().from(clinics).where(eq(clinics.id, clinicId)).limit(1);
    
    if (clinicRecord.length > 0) {
      const clinic = clinicRecord[0];
      const trackingUrl = `${process.env.NEXT_PUBLIC_BASE_URL || "https://doctor.naturexpress.in"}/clinic/${clinic.slug}/track/${finalAppointmentId}`;
      
      // Fire SMS notification (awaiting ensures serverless execution context does not freeze before delivery)
      try {
        await sendNotification("sms", "booking_confirmation", {
          appointmentId: finalAppointmentId,
          patientPhone,
          patientName,
          clinicName: clinic.name,
          doctorName: clinic.doctorName,
          appointmentDate: dateStr,
          appointmentTime: timeStr,
          trackingUrl,
        });
      } catch (smsErr) {
        console.error("SMS notification delivery error (booking preserved):", smsErr);
      }

    }

    return { success: true, appointmentId: finalAppointmentId, tokenNumber: finalTokenNumber };
  } catch (error: any) {
    // Check for Postgres unique constraint violation
    if (error?.code === "23505" || error?.message?.includes("unique")) {
      return { error: "This slot was just taken! Please select another time." };
    }
    // Return custom errors thrown from within the transaction
    if (error instanceof Error && error.message) {
      return { error: error.message };
    }
    console.error("Booking error:", error);
    return { error: "Failed to create booking. Please try again." };
  }
}

export async function findPatientAppointment(clinicId: string, phone: string) {
  try {
    // 0. Check if it's a demo lead first to bypass real lookups
    const { doctorLeads } = await import("@/db/schema");
    const leads = await db.select({ slug: doctorLeads.clinicSlug }).from(doctorLeads).where(eq(doctorLeads.id, clinicId)).limit(1);
    if (leads.length > 0) {
      return { appointmentId: `demo-${leads[0].slug || clinicId}` };
    }

    const todayStr = getClinicTodayDate();
    
    // 1. Try to find an appointment for today
    let appts = await db
      .select({ id: appointments.id })
      .from(appointments)
      .where(
        and(
          eq(appointments.clinicId, clinicId),
          eq(appointments.patientPhone, phone),
          eq(appointments.appointmentDate, todayStr)
        )
      )
      .limit(1);

    if (appts.length > 0) {
      return { appointmentId: appts[0].id };
    }

    // 2. If no appointment today, find the first upcoming appointment
    appts = await db
      .select({ id: appointments.id })
      .from(appointments)
      .where(
        and(
          eq(appointments.clinicId, clinicId),
          eq(appointments.patientPhone, phone),
          ne(appointments.status, "cancelled"),
          ne(appointments.status, "completed"),
          ne(appointments.status, "no_show")
        )
      )
      .limit(1);

    if (appts.length > 0) {
      return { appointmentId: appts[0].id };
    }

    return { error: "No active appointments found for this mobile number." };
  } catch (error) {
    console.error("Failed to find appointment:", error);
    return { error: "Something went wrong. Please try again." };
  }
}
