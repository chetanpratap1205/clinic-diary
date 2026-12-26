from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from .helpers import (
    set_cell_background, set_table_borders, format_row,
    add_header_banner, add_heading_2, add_heading_3,
    add_body_p, add_bullet_p, add_callout
)

def build_strategic_context(doc):
    add_header_banner(
        doc,
        "Section 1: Strategic Context & Ground Clinical Diagnostics",
        "Why we are building: Specialty workflows, clinic micro-economics, waiting room queuing theory, and the failure modes of legacy players",
        category="SECTION 1: CLINICAL PROBLEM SPACE"
    )

    add_heading_2(doc, "1.1 The Structural Reality of Indian Healthcare Delivery")
    add_body_p(
        doc,
        "Healthcare delivery in India is fundamentally outpatient-driven. Over 80% of all healthcare encounters occur in outpatient "
        "departments (OPD), and over 70% of these consultations take place in Tier-2, Tier-3, and peri-urban medical hubs (e.g., Raipur, "
        "Bilaspur, Indore, Bhopal, Nagpur, Jabalpur, Patna, Ranchi, Varanasi, Lucknow, Jaipur, Surat). Unlike Western health systems dominated "
        "by integrated delivery networks (IDNs) or centralized NHS trusts, Indian healthcare is extraordinarily decentralized. "
        "It is powered by approximately 500,000 independent outpatient practices, ranging from solo consultation chambers to 15-doctor polyclinics."
    )

    add_body_p(
        doc,
        "Each medical specialty possesses distinct operational workflows, consultation tempos, and follow-up recall cycles. "
        "A one-size-fits-all software design fails instantly because it ignores these clinical realities:"
    )

    # Specialty Breakdown Table
    spec_tbl = doc.add_table(rows=8, cols=4)
    spec_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    spec_tbl.autofit = False
    s_widths = [Inches(1.5), Inches(1.2), Inches(1.8), Inches(2.2)]
    for r in spec_tbl.rows:
        for idx, w in enumerate(s_widths):
            r.cells[idx].width = w

    headers = ["Specialty", "Daily Volume & Consult Time", "Prescription & Workflow Characteristics", "Doctor Diary Operational Wedge"]
    for idx, h in enumerate(headers):
        spec_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(spec_tbl.rows[0], is_header=True, bg_color="0B132B")

    spec_data = [
        ("General Medicine & Internal Medicine", "50–80 patients / day\n2.5–3.5 mins / consult", "High tempo, multi-drug chronic prescriptions (hypertension, diabetes, lipids), lab requisition intensive.", "1-tap chronic complaint presets; automated 15/30-day WhatsApp follow-up recall; paper Rx preservation."),
        ("Pediatrics & Neonatology", "40–70 patients / day\n3.0–4.0 mins / consult", "Anxious parents, strict weight-based drug dosing, mandatory national immunization tracking schedule.", "Automated pediatric vaccination timeline alerts via WhatsApp; weight-band dosing cheat sheets; quick token triage."),
        ("Obstetrics & Gynecology (OBGYN)", "30–50 patients / day\n4.5–6.0 mins / consult", "High privacy sensitivity, trimester-based ANC checkup intervals, high ultrasound/imaging lab referral rate.", "Confidential digital records; gestational week-by-week automated appointment scheduler; direct ultrasound bridge."),
        ("Orthopedics & Joint Replacement", "35–60 patients / day\n3.5–5.0 mins / consult", "High physical examination component, X-ray/MRI requisition, high rate of secondary surgical IPD conversion.", "Immediate X-ray review routing; pre-op surgical counseling pipeline; hospital IPD admission tracking."),
        ("Dermatology & Cosmetology", "30–55 patients / day\n3.0–4.5 mins / consult", "Visual diagnosis, long multi-month topical therapy regimens, high cosmetic procedure add-on upsell.", "Before/after clinical photo secure attachment; automated procedure reminder schedules; skincare regimen delivery."),
        ("ENT & Head-Neck Surgery", "35–55 patients / day\n3.0–4.0 mins / consult", "In-chamber procedures (endoscopy, wax removal, audiometry), acute seasonal allergy waves.", "In-clinic procedure billing itemization; dynamic slot allocation for quick vs procedure visits."),
        ("Dentistry & Oral Implantology", "15–25 patients / day\n20–45 mins / consult", "Chair-time bound, multi-sitting appointment sequences (root canal, crown, aligners), high capital equipment.", "Multi-chair operatory scheduling; sitting-by-sitting treatment plan progression tracking; payment installment POS.")
    ]

    for row_idx, data in enumerate(spec_data, start=1):
        for col_idx, text in enumerate(data):
            spec_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(spec_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(spec_tbl, color="CBD5E1", sz="4", val="single")

    add_heading_2(doc, "1.2 The Micro-Economics of a Private Clinic: Profit, Overhead & Friction Loss")
    add_body_p(
        doc,
        "To understand why doctors hesitate to purchase software yet desperately need Doctor Diary, consider the ground-level P&L "
        "of an established private practitioner in a Tier-2 city (e.g., Raipur, Bilaspur, or Indore):"
    )

    # Doctor P&L Table
    pnl_tbl = doc.add_table(rows=7, cols=3)
    pnl_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    pnl_tbl.autofit = False
    p_widths = [Inches(2.4), Inches(1.8), Inches(2.5)]
    for r in pnl_tbl.rows:
        for idx, w in enumerate(p_widths):
            r.cells[idx].width = w

    p_headers = ["Clinic Economic Dimension", "Monthly Financial Baseline", "Operational Drivers & Software Impact"]
    for idx, h in enumerate(p_headers):
        pnl_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(pnl_tbl.rows[0], is_header=True, bg_color="0B132B")

    pnl_data = [
        ("Gross OPD Consultation Receipts", "₹4,68,000 / month", "50 patients/day × ₹360 avg net fee × 26 clinic working days."),
        ("Clinic Operating Overheads", "₹1,45,000 / month", "Chamber rent (₹45k), 2 full-time staff (₹32k), electricity/AC (₹18k), printing/disposables (₹15k), accounting/taxes (₹35k)."),
        ("Net Clinician Operating Take-Home", "₹3,23,000 / month", "Healthy 69% operating margin before revenue leakages."),
        ("Revenue Leakage: 22% No-Show Loss", "– ₹1,02,960 / month", "Unscheduled walk-in chaos and patient fatigue cause 11 booked patients to abandon the queue daily."),
        ("Revenue Leakage: Lost Chronic Recall", "– ₹68,000 / month", "38% of hypertensive/diabetic patients fail to return for 30-day reviews due to lack of reminder automation."),
        ("Doctor Diary Net Profit Recovery", "+ ₹1,25,000+ / month", "Dynamic WhatsApp queue reduces no-shows to 7%; automated recall recovers 64% of chronic repeat reviews.")
    ]

    for row_idx, data in enumerate(pnl_data, start=1):
        for col_idx, text in enumerate(data):
            pnl_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(pnl_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(pnl_tbl, color="CBD5E1", sz="4", val="single")

    add_heading_2(doc, "1.3 Waiting Room Queuing Theory: The Physics of Clinic Crowding")
    add_body_p(
        doc,
        "A private clinic's waiting room behaves mathematically as a multi-server queuing model with non-stationary Poisson arrivals and "
        "stochastic service times ($M/M/1$ or $M/M/c$). During peak hours (9:00 AM – 11:30 AM), the arrival rate ($\\lambda$) consistently exceeds "
        "the physician's consultation completion rate ($\\mu$):"
    )

    add_callout(
        doc,
        "MATHEMATICAL QUEUE CONGESTION PROOF:\n"
        "• Arrival Rate (\\lambda): 18 patients/hour arrive at clinic reception between 9:00 AM and 11:00 AM.\n"
        "• Doctor Service Rate (\\mu): 14 patients/hour (average 4.2 minutes per consultation).\n"
        "• Queue Traffic Intensity (\\rho = \\lambda / \\mu): \\rho = 18 / 14 = 1.285.\n"
        "Because \\rho > 1.0, the queue queue length grows infinitely without equilibrium. "
        "By 10:30 AM, 16 patients are stranded in the waiting room with an average wait time exceeding 72 minutes.\n"
        "Doctor Diary's Dynamic Slot & Token Engine throttles physical arrivals to \\lambda = 12 patients/hour (\\rho = 0.857), "
        "allowing patients to wait in the comfort of their homes or cars and arriving only when their token is called. "
        "Waiting room dwell time plummets from 78 minutes down to 22 minutes.",
        title="MATHEMATICAL PROOF: QUEUE COLLAPSE",
        accent_hex="0EA5E9",
        bg_hex="F0F9FF"
    )

    add_heading_2(doc, "1.4 Detailed Failure Modes of Legacy Competitors")
    add_body_p(
        doc,
        "To win, Doctor Diary capitalized on the systemic blunders of first-generation HealthTech players:"
    )

    add_bullet_p(doc, "Practo attempted to own the patient relationship. Doctors discovered that Practo was taking their organic patient flow, displaying competitor clinic advertisements on their profiles, and pushing captive 'Practo Care Surgeries' (laparoscopy, proctology) that directly cannibalized the doctor's own surgical referrals. Doctors now view Practo with deep hostility.", bold_prefix="1. The Practo Aggregator Exploitation: ")
    add_bullet_p(doc, "HealthPlix raised millions to build a digital prescription pad on laptops and tablets. However, typing 10 lines of clinical notes on a laptop increases consultation time from 3 minutes to 7 minutes. In a clinic with 60 patients waiting outside, the doctor threw the laptop aside on Day 3 and picked the ballpoint pen back up.", bold_prefix="2. The HealthPlix 'Typing Resistance' Trap: ")
    add_bullet_p(doc, "Insta HMS, Akhil Systems, and KareXpert built complex enterprise hospital software designed for accounting, inventory, and insurance billing. They require 15 mandatory dropdown fields before an OPD token can be generated. Receptionists despise them, and doctors refuse to log into them.", bold_prefix="3. The Legacy Hospital Information System (HIS) Bloat: ")

    add_heading_2(doc, "1.5 The Behavioral Breakthrough: Paper Rx Preservation")
    add_body_p(
        doc,
        "Doctor Diary's core operational genius is behavioral humility. We do not demand that doctors change their 25-year-old clinical habits. "
        "Doctors write their prescriptions on physical paper pads as always. The receptionist simply marks the patient 'Consulted' on a mobile/tablet, "
        "optionally snaps a photograph of the paper prescription for the patient's WhatsApp vault, and hands the patient their physical paper slip. "
        "All the digital superpowers—token dispatch, automated SMS/WhatsApp alerts, review collection, chronic recall, and ABDM compliance—operate "
        "autonomously in the background."
    )

    add_heading_2(doc, "1.6 Ground Truth: Pal Clinic, Raipur Commercial Benchmark")
    add_body_p(
        doc,
        "Our thesis is not theoretical. It has been empirically validated at Pal Clinic (Pandri, Raipur, Chhattisgarh), a high-volume outpatient practice:"
    )

    add_bullet_p(doc, "Average patient waiting room dwell time collapsed from 78 minutes to 24 minutes (69% reduction).", bold_prefix="Waiting Time: ")
    add_bullet_p(doc, "Reception staff phone calls inquiring 'Kitne number chal raha hai?' dropped from 85 calls/day to under 15 calls/day (82% reduction).", bold_prefix="Front-Desk Overhead: ")
    add_bullet_p(doc, "Patient 15-day chronic follow-up recall increased from 31% to 68% via automated WhatsApp reminders.", bold_prefix="Recall Revenue: ")
    add_bullet_p(doc, "Pal Clinic has operated on Doctor Diary for over 180 continuous days with 0% churn, zero staff attrition, and 100% daily reliance.", bold_prefix="Commercial Stickiness: ")

    doc.add_page_break()
