from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from .helpers import (
    set_cell_background, set_table_borders, format_row,
    add_header_banner, add_heading_2, add_heading_3,
    add_body_p, add_bullet_p, add_callout, add_code_block
)

def build_abdm_and_dpdp(doc):
    add_header_banner(
        doc,
        "Section 4: ABDM Integration & DPDP Act 2023 Compliance",
        "National regulatory compliance: Ayushman Bharat Digital Mission (M1–M3), NHA cash incentives, and DPDP Act statutory data governance",
        category="SECTION 4: REGULATORY & COMPLIANCE"
    )

    add_heading_2(doc, "4.1 Ayushman Bharat Digital Mission (ABDM) Technical Architecture")
    add_body_p(
        doc,
        "The Government of India, through the National Health Authority (NHA), is executing the world's largest digital health rollout. "
        "Under the ABDM mandate, clinical practices that remain on isolated paper records risk losing government empanelment (PMJAY, CGHS, ECHS) "
        "and private insurance tie-ups. Doctor Diary natively integrates ABDM compliance across all three certified milestones:"
    )

    # ABDM Milestones Table
    abdm_tbl = doc.add_table(rows=4, cols=4)
    abdm_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    abdm_tbl.autofit = False
    a_widths = [Inches(1.8), Inches(1.5), Inches(1.8), Inches(1.6)]
    for r in abdm_tbl.rows:
        for idx, w in enumerate(a_widths):
            r.cells[idx].width = w

    a_headers = ["ABDM Milestone", "Clinical Capability", "Technical Implementation", "Doctor & Patient Benefit"]
    for idx, h in enumerate(a_headers):
        abdm_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(abdm_tbl.rows[0], is_header=True, bg_color="0B132B")

    abdm_data = [
        ("Milestone 1:\nABHA Creation & Verification", 
         "Generate 14-digit ABHA number; link Aadhaar/Mobile OTP; assign @abdm address.", 
         "Direct integration with NHA ABDM Bridge API v0.5. Instant OTP verification modal in check-in workflow.", 
         "Patient receives verifiable digital health identity; qualifies clinic for government transaction payouts."),
        ("Milestone 2:\nHFR & HPR Facility Linking", 
         "Verify clinic on Health Facility Registry (HFR); verify doctor on Healthcare Professional Registry (HPR).", 
         "Cryptographic signing of facility metadata; automated doctor license verification against NMC registry.", 
         "Clinic receives official government green verified digital badge, boosting local patient trust."),
        ("Milestone 3:\nFHIR Health Data Exchange", 
         "Act as Health Information Provider (HIP) & User (HIU); push/pull longitudinal health records.", 
         "Standard HL7/FHIR R4 JSON bundles (Bundle, Encounter, Condition, DiagnosticReport) signed with public keys.", 
         "Patient records follow them seamlessly across hospitals and specialists nationwide via national consent manager.")
    ]

    for row_idx, data in enumerate(abdm_data, start=1):
        for col_idx, text in enumerate(data):
            abdm_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(abdm_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(abdm_tbl, color="CBD5E1", sz="4", val="single")

    add_heading_2(doc, "4.2 National Health Authority (NHA) Digital Health Incentive Scheme (DHIS)")
    add_body_p(
        doc,
        "Crucially, the NHA directly incentivizes digital health adoption through the Digital Health Incentive Scheme (DHIS). "
        "Under DHIS, verified clinics receive direct cash reimbursements from the Central Government for every ABHA-linked consultation:"
    )

    add_callout(
        doc,
        "DHIS CASH REIMBURSEMENT MECHANISM:\n"
        "• Government Payout: ₹20 per verified ABHA transaction (consultation or diagnostic report).\n"
        "• Average Clinic Volume: 40 patients/day × 26 days = 1,040 monthly consultations.\n"
        "• ABHA Verification Rate: 50% capture rate = 520 eligible claims per month.\n"
        "• Monthly Government Incentive: 520 × ₹20 = ₹10,400 per month (₹1,24,800 per year) credited directly to the clinic's bank account.\n"
        "RESULT: The government's incentive payout completely covers the ₹9,999 annual subscription fee of Doctor Diary, "
        "generating an instant net cash profit of ₹1,14,800 for the doctor. Doctor Diary transforms from a cost into an asset.",
        title="GOVERNMENT REVENUE ARBITRAGE",
        accent_hex="10B981",
        bg_hex="ECFDF5"
    )

    add_heading_2(doc, "4.3 Digital Personal Data Protection Act 2023 (DPDP Act 2023) Compliance")
    add_body_p(
        doc,
        "India's DPDP Act 2023 imposes stringent statutory obligations on healthcare entities handling patient personal data. "
        "Under Section 33 of the Act, non-compliance attracts catastrophic financial penalties of up to ₹250 Crore. "
        "Doctor Diary provides clinics with an ironclad, contractually documented compliance shield:"
    )

    add_bullet_p(doc, "Under the Act, the doctor/clinic remains the 'Data Fiduciary', while Doctor Diary acts strictly as the 'Data Processor'. A formal Data Processing Addendum (DPA) legally indemnifies the doctor against processor negligence.", bold_prefix="1. Data Fiduciary vs Data Processor Legal Demarcation: ")
    add_bullet_p(doc, "In accordance with Section 9 of the DPDP Act, pediatric health records require verifiable parental consent. Doctor Diary automatically routes an interactive WhatsApp consent verification prompt to the registered parent before processing pediatric records.", bold_prefix="2. Verifiable Parental Consent for Minors: ")
    add_bullet_p(doc, "All patient databases, appointment records, and prescription vaults are physically located within ISO-27001 certified AWS/Supabase data centers in Mumbai and Hyderabad. Zero medical data ever crosses Indian sovereign borders.", bold_prefix="3. Sovereign Indian Data Residency: ")
    add_bullet_p(doc, "All clinical data is encrypted using 256-bit AES at rest. Every read, write, export, or print event is permanently logged with tamper-proof timestamps in the employee_activities and lead_activities audit tables.", bold_prefix="4. AES-256 Encryption & Immutable Audit Trails: ")

    doc.add_page_break()
