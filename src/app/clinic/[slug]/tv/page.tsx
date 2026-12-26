import { db } from "@/db";
import { clinics, appointments, doctorLeads } from "@/db/schema";
import type { Clinic, Appointment } from "@/db/schema";
import { eq, and } from "drizzle-orm";
import { getClinicTodayDate } from "@/lib/timezone";
import { notFound } from "next/navigation";
import { TVQueueDisplay } from "@/components/tv/tv-queue-display";

export const revalidate = 0; // Dynamic route for TV

export default async function ClinicTVPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const [clinic] = await db
    .select()
    .from(clinics)
    .where(eq(clinics.slug, slug))
    .limit(1);

  if (clinic) {
    const today = getClinicTodayDate();
    const todayAppts = await db
      .select()
      .from(appointments)
      .where(
        and(
          eq(appointments.clinicId, clinic.id),
          eq(appointments.appointmentDate, today)
        )
      )
      .orderBy(appointments.appointmentTime);

    return <TVQueueDisplay clinic={clinic} initialAppts={todayAppts} isPreview={false} />;
  }

  // Fallback: Never 404 on a branded doctorLeads preview slug during a live clinic demo
  const [lead] = await db
    .select()
    .from(doctorLeads)
    .where(eq(doctorLeads.clinicSlug, slug))
    .limit(1);

  if (!lead) {
    notFound();
  }

  const today = getClinicTodayDate();
  const previewClinic = {
    id: lead.id,
    name: lead.clinicName || `${lead.doctorName}'s Clinic`,
    doctorName: lead.doctorName,
    slug: lead.clinicSlug || slug,
    specialty: lead.specialty || "Specialty Clinic",
    phone: lead.phone,
    themeColor: "#0d9488",
  } as unknown as Clinic;

  const now = new Date();
  const previewAppts = [
    {
      id: "preview-1",
      clinicId: lead.id,
      patientName: "Aarav Sharma",
      tokenNumber: 12,
      appointmentDate: today,
      appointmentTime: "10:30",
      status: "in_consultation",
      visitType: "consultation",
      createdAt: now,
    },
    {
      id: "preview-2",
      clinicId: lead.id,
      patientName: "Priya Verma",
      tokenNumber: 13,
      appointmentDate: today,
      appointmentTime: "10:45",
      status: "checked_in",
      visitType: "follow_up",
      createdAt: now,
    },
    {
      id: "preview-3",
      clinicId: lead.id,
      patientName: "Rohan Jain",
      tokenNumber: 14,
      appointmentDate: today,
      appointmentTime: "11:00",
      status: "confirmed",
      visitType: "consultation",
      createdAt: now,
    },
    {
      id: "preview-4",
      clinicId: lead.id,
      patientName: "Neha Gupta",
      tokenNumber: 15,
      appointmentDate: today,
      appointmentTime: "11:15",
      status: "confirmed",
      visitType: "walk_in",
      createdAt: now,
    },
    {
      id: "preview-5",
      clinicId: lead.id,
      patientName: "Vikram Patel",
      tokenNumber: 11,
      appointmentDate: today,
      appointmentTime: "10:15",
      status: "completed",
      visitType: "consultation",
      createdAt: now,
    },
  ] as unknown as Appointment[];

  return <TVQueueDisplay clinic={previewClinic} initialAppts={previewAppts} isPreview={true} />;
}
