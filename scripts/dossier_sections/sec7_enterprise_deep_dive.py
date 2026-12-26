from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from .helpers import (
    set_cell_background, set_table_borders, format_row,
    add_header_banner, add_heading_2, add_heading_3,
    add_body_p, add_bullet_p, add_callout
)

def build_enterprise_deep_dive(doc):
    add_header_banner(
        doc,
        "Section 6: Deep-Dive: The Enterprise Plan Architecture",
        "The primary commercial growth engine: Polyclinics, hospital surgical funnels, rural telemedicine, pharma/lab alliances, and corporate buyouts",
        category="SECTION 6: THE ENTERPRISE PLAN"
    )

    add_heading_2(doc, "6.1 Strategic Rationale: Moving from Micro-SaaS to High-Ticket Enterprise Licensing")
    add_body_p(
        doc,
        "The fatal mistake of consumer HealthTech in India is chasing millions of micro-SaaS subscriptions (₹500 to ₹1,000/month). "
        "Collecting micro-payments from thousands of doctors results in high sales churn, payment gateway friction, and ballooning collection overhead. "
        "Doctor Diary shifts focus decisively to High-Ticket Enterprise B2B Licensing (contracts ranging from ₹1.5 Lakhs to ₹18.5 Lakhs). "
        "In Tier-2/3 India, polyclinic operators, nursing home syndicates, and regional hospital networks command enormous cash flow "
        "and are desperate for software that solves administrative chaos, stops revenue leakage, and accelerates surgical admissions."
    )

    add_heading_2(doc, "6.2 The Three Enterprise Commercial Contracting Vehicles")
    add_body_p(
        doc,
        "We structure Enterprise engagements into three distinct legal and commercial contracting vehicles:"
    )

    # Enterprise Vehicles Table
    ent_tbl = doc.add_table(rows=4, cols=4)
    ent_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    ent_tbl.autofit = False
    e_widths = [Inches(1.8), Inches(1.5), Inches(1.8), Inches(1.6)]
    for r in ent_tbl.rows:
        for idx, w in enumerate(e_widths):
            r.cells[idx].width = w

    e_headers = ["Enterprise Tier", "Deal Size & Terms", "Scope of Deliverables", "Commercial Margin & Annuity"]
    for idx, h in enumerate(e_headers):
        ent_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(ent_tbl.rows[0], is_header=True, bg_color="0B132B")

    ent_data = [
        ("Tier 1: Corporate White-Label Buyout", 
         "₹10.0L to ₹18.5L Upfront\n+ 15% to 20% Annual AMC", 
         "Full source-customized deployment; private tenant VPC hosting; bespoke hospital branding; custom HIS/EMR integrations; ABDM M1/M2/M3 certification.", 
         "82% Net Gross Margin; ₹2.5L to ₹3.5L recurring annual AMC per deployment."),
        ("Tier 2: Multi-Doctor Polyclinic License", 
         "₹45,000 to ₹1,50,000 / yr\n(Based on doctor count)", 
         "Central multi-doctor queue switcher; multi-room token displays; in-house pharmacy/lab POS; fine-grained RBAC staff access; 48-hr white-glove setup.", 
         "91% Net Gross Margin; paid annually upfront with zero churn history."),
        ("Tier 3: Territory Master Franchise", 
         "₹2.5L to ₹5.0L Upfront Fee\n+ 12% to 15% Net RevShare", 
         "Exclusive commercial territory rights for an entire district/city; partner leads local doctor acquisition; Pratwi provides software, SLA, and cloud updates.", 
         "100% upfront margin on license fee; zero local CAC expansion.")
    ]

    for row_idx, data in enumerate(ent_data, start=1):
        for col_idx, text in enumerate(data):
            ent_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(ent_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(ent_tbl, color="CBD5E1", sz="4", val="single")

    add_heading_2(doc, "6.3 Segment A: Multi-Doctor Polyclinic Operating System")
    add_body_p(
        doc,
        "Polyclinics (facilities housing between 4 and 15 consulting specialists sharing reception, pharmacy, and diagnostic services) "
        "represent our highest-velocity enterprise wedge. Standard software fails because doctors share consulting rooms across morning "
        "and evening shifts, while receptionists must manage multiple doctor queues simultaneously."
    )

    add_heading_3(doc, "1. Centralized Multi-Doctor Staff Switcher")
    add_body_p(
        doc,
        "A single receptionist monitors up to 15 active consultation rooms on one unified glassmorphic dashboard. "
        "With one click, the receptionist can: (a) view live queue lengths per chamber, (b) dynamically reassign patients if Dr. Verma is called to emergency, "
        "(c) pause a doctor's queue for a 15-minute break, and (d) push real-time queue alerts to waiting room TV monitors and patient WhatsApp bots."
    )

    add_heading_3(doc, "2. Department Smart TV Token Display & Multi-Lingual Voice TTS")
    add_body_p(
        doc,
        "Doctor Diary turns any standard Android Smart TV or HDMI dongle into an intelligent department token display. "
        "When token #24 is summoned, the screen updates with a clean visual alert while an integrated text-to-speech (TTS) engine "
        "announces the token in Hindi and English: 'Token number 24, please proceed to Room Number 3 — Dr. Sharma'. "
        "This completely eliminates waiting room shouting and brings corporate hospital polish to regional polyclinics."
    )

    add_heading_3(doc, "3. Automated Split-Fee Accounting Engine")
    add_body_p(
        doc,
        "Polyclinic owners struggle with complex doctor fee reconciliation at the end of each day. Doctor Diary automates this mathematically: "
        "Consultation receipts are automatically split based on contractual rules (e.g., 70% to visiting doctor, 30% to polyclinic facility), "
        "with automated deductions for clinic disposables, ECG strips, and in-house pharmacy cuts. Doctors receive daily automated WhatsApp "
        "earning settlements, building unbreakable trust with polyclinic management."
    )

    add_heading_2(doc, "6.4 Segment B: Hospital OPD-to-IPD Surgical Escalation Funnel")
    add_body_p(
        doc,
        "For 50 to 200-bed regional secondary care hospitals (e.g., our validated prototype with Vishesh Jupiter Hospital and Medyseva), "
        "outpatient consultations are not an end in themselves—they are the top of the funnel for high-margin Inpatient Department (IPD) surgeries. "
        "A hospital that relies on manual paper records loses 60% of its surgical candidates because patients take their prescriptions to outside diagnostic "
        "centers or choose competing surgical facilities."
    )

    add_callout(
        doc,
        "AUDITABLE HOSPITAL IPD ESCALATION MATHEMATICS:\n"
        "• Network Scale: 500 peripheral telemedicine kendras or 25 referring regional polyclinics.\n"
        "• Monthly OPD Consultations: 120,000 patient encounters.\n"
        "• Surgical / Tertiary Escalation Rate: 1.2% require secondary/tertiary surgical or ICU admission (1,440 candidates/month).\n"
        "• Hospital Referral Conversion Rate: 10% convert to the parent hospital via automated triage & cashless counseling (144 admissions/month).\n"
        "• Average Tertiary Admission Ticket: ₹65,000 (General surgery, Laparoscopy, Ortho joint replacement, Cardiology, ICU).\n"
        "• Gross Monthly Hospital Inpatient Revenue: 144 × ₹65,000 = ₹93.6 Lakhs/month (₹11.23 Crore/year).\n"
        "• Hospital EBITDA Margin (45%): ₹42.1 Lakhs net monthly profit generated strictly through digital OPD referral tracking.\n"
        "RESULT: For a hospital CEO, paying ₹12.5 Lakhs for Doctor Diary's enterprise deployment delivers an annualized 8.9x ROI "
        "in net new surgical cash flow within 12 months.",
        title="MATHEMATICAL PROOF: EMR-TO-IPD HOSPITAL SURGICAL ROI",
        accent_hex="10B981",
        bg_hex="ECFDF5"
    )

    add_heading_3(doc, "Pre-Anesthetic Checkup (PAC) & TPA Insurance Pipeline")
    add_body_p(
        doc,
        "When an OPD specialist flags a surgical indication (e.g., cholelithiasis, ACL tear, cataract, fibroid), Doctor Diary automatically: "
        "(1) creates an active IPD lead in the hospital admission portal, (2) schedules pre-anesthetic checkup (PAC) appointments, "
        "and (3) transmits patient policy details to the hospital's TPA insurance desk for cashless pre-authorization (under PMJAY, Medi Assist, "
        "Star Health, Vidal, or ICICI Lombard), ensuring zero patient drop-off."
    )

    add_heading_2(doc, "6.5 Segment C: Rural Telemedicine Kendra Networks (Medyseva 500+ Hubs)")
    add_body_p(
        doc,
        "In rural and peri-urban India, assisted telemedicine kendras bridge the severe shortage of specialist doctors. "
        "Working with networks like Medyseva (500+ rural kendras):"
    )
    add_bullet_p(doc, "Video calls dynamically throttle from 1080p down to 128 kbps audio-video when signal degrades on rural 3G/4G towers, ensuring consults are never dropped mid-examination.", bold_prefix="Adaptive Low-Bandwidth WebRTC: ")
    add_bullet_p(doc, "The rural Village Level Entrepreneur (VLE) inputs patient vitals (BP, SpO2, Blood Sugar, Temperature) on a tablet; the remote specialist in Indore or Raipur reviews vitals and clicks 1-tap diagnostic presets, reducing consult time from 7.5 mins to 2.3 mins.", bold_prefix="Assisted VLE Workflow: ")
    add_bullet_p(doc, "Central telemedicine panels save 5.2 minutes per consultation. At 4,000 daily consults across 500 kendras, this saves 346 doctor hours daily, cutting specialist payroll expenses by over ₹12.5 Lakhs per month.", bold_prefix="Panel Payroll Optimization: ")

    add_heading_2(doc, "6.6 Segment D: Pharma & Diagnostic Alliances (Notion Pharma & Nandani Labs)")
    add_body_p(
        doc,
        "Traditional pharmaceutical field marketing is notoriously inefficient—Medical Representatives (MRs) spend 3 to 4 hours waiting outside "
        "clinic chambers just for a 2-minute detailing pitch. Partnering with regional manufacturers (Notion Pharma) and diagnostic chains (Nandani Laboratories):"
    )
    add_bullet_p(doc, "Doctors access verified digital brand monographs (e.g., Pantamac-DSR, Megafenac-SP, Montemac-L). Standardization drops outside chemist substitution from 38% down to under 12%, protecting manufacturer trade margins.", bold_prefix="Digital Formulary & Brand Monographs: ")
    add_bullet_p(doc, "18% of routine OPD consultations require diagnostic investigations. Doctor Diary bridges this directly to partner labs: 25% of patients opt for automated WhatsApp home sample collection at an average ticket of ₹450, generating ₹18 Lakhs+ in monthly high-margin lab profit across 25 clinics.", bold_prefix="Diagnostic e-Requisitions: ")
    add_bullet_p(doc, "Software provides structured digital detailing collateral and tracks prescription brand recall, cutting MR field waiting friction by 50% and doubling field sales efficiency.", bold_prefix="Field Force ROI Amplification: ")

    add_heading_2(doc, "6.7 Segment E: Territory Master Franchise Architecture")
    add_body_p(
        doc,
        "To scale rapidly without maintaining bloated direct field sales payroll across hundreds of districts, Doctor Diary licenses "
        "Territory Master Franchises to established regional healthcare entrepreneurs and distribution syndicates:"
    )
    add_bullet_p(doc, "Exclusive commercial rights for an entire municipal corporation or revenue district (e.g., Raipur District, Indore Urban, Nagpur East).", bold_prefix="Territory Exclusivity: ")
    add_bullet_p(doc, "Franchisee pays an upfront territory fee of ₹2.5 Lakhs to ₹5.0 Lakhs, locking their exclusive commercial rights for 3 years.", bold_prefix="Upfront Franchise Fee: ")
    add_bullet_p(doc, "Franchisee earns a lucrative 12% to 15% net cash commission on all clinic subscriptions, polyclinic setups, and hardware starter kits sold within their territory.", bold_prefix="Recurring Revenue Share: ")
    add_bullet_p(doc, "Franchisees are bound by strict minimum quarterly activation quotas (minimum 5 new paying clinics per quarter). Failure to meet quotas triggers automatic forfeiture of exclusivity.", bold_prefix="Performance Quotas & Clawbacks: ")

    add_heading_2(doc, "6.8 Enterprise SLA Commitments & White-Glove Concierge Migration")
    add_body_p(
        doc,
        "Enterprise healthcare clients demand institutional reliability. Our Master Services Agreement (MSA) includes strict SLA commitments:"
    )
    add_bullet_p(doc, "99.99% cloud availability guarantee. Any downtime exceeding 4.3 minutes per month triggers automatic 10% credit penalties on annual AMC billing.", bold_prefix="99.99% Cloud Uptime SLA: ")
    add_bullet_p(doc, "Severity-1 incidents (clinic queue blocked) receive a guaranteed 15-minute response and 2-hour resolution SLA, backed by an emergency WhatsApp escalation hotline.", bold_prefix="15-Minute Critical Support: ")
    add_bullet_p(doc, "Within 48 hours of contract signing, two dedicated technical concierges arrive on-site at the polyclinic/hospital. They digitize historical registers, configure TV displays, train staff, and ensure zero operational disruption.", bold_prefix="48-Hour Concierge Migration SLA: ")
    add_bullet_p(doc, "Source code escrow options available for Tier-1 Corporate Buyouts (deposited with authorized escrow agents), giving hospital boards absolute institutional peace of mind.", bold_prefix="Source Code Escrow: ")

    doc.add_page_break()
