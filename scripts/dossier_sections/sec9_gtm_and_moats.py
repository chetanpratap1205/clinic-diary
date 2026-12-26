from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from .helpers import (
    set_cell_background, set_table_borders, format_row,
    add_header_banner, add_heading_2, add_heading_3,
    add_body_p, add_bullet_p, add_callout
)

def build_gtm_and_moats(doc):
    add_header_banner(
        doc,
        "Section 8: Go-To-Market Playbook, Competitive Landscape & Moats",
        "Field distribution mechanics, Channel Partner SLA, 10-point competitive matrix, Porter's Five Forces, and defensive moats",
        category="SECTION 8: GTM & COMPETITIVE STRATEGY"
    )

    add_heading_2(doc, "8.1 Ground Relationship Selling: Why Performance Ads Fail in Tier-2 Healthcare")
    add_body_p(
        doc,
        "Venture-funded SaaS platforms waste enormous sums running Meta and Google Search campaigns targeting Indian physicians. "
        "In Tier-2 and Tier-3 healthcare, digital performance ads achieve abysmal conversion (<0.4%). "
        "A senior pediatrician or chief of surgery will never purchase clinic operating software from a Facebook banner. "
        "Medical communities in regional India operate on hierarchical peer trust, personal introductions, and physical face-to-face demonstrations."
    )

    add_heading_2(doc, "8.2 The 'Land & Expand' Polyclinic Beachhead Strategy")
    add_body_p(
        doc,
        "Doctor Diary's customer acquisition playbook targets dense healthcare clusters (e.g., Katora Talab, Pandri, Phool Chowk in Raipur; "
        "Palasia in Indore; Dhantoli in Nagpur):"
    )
    add_bullet_p(doc, "We identify the most respected 6-to-10 doctor polyclinic in a medical cluster. We offer the medical director a 14-day zero-risk trial of our queue manager, complete with acrylic stands and smart TV display integration.", bold_prefix="Step 1: The Anchor Polyclinic: ")
    add_bullet_p(doc, "Once the front-desk staff experiences the elimination of waiting room chaos and phone inquiries, the clinic becomes our living regional showroom.", bold_prefix="Step 2: Receptionist & Staff Advocacy: ")
    add_bullet_p(doc, "Visiting specialists who consult at the polyclinic observe the software in live operation. Within 60 days, 35% of visiting doctors adopt Doctor Diary for their own independent evening chambers, creating viral localized expansion at zero CAC.", bold_prefix="Step 3: Viral Specialist Spillover: ")

    add_heading_2(doc, "8.3 Channel Partner Commission Structure & SLA Matrix")
    add_body_p(
        doc,
        "To scale rapidly without maintaining a bloated in-house field sales payroll, Doctor Diary operates a formalized Channel Partner Program:"
    )

    # SLA Commission Table
    sla_tbl = doc.add_table(rows=5, cols=4)
    sla_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    sla_tbl.autofit = False
    sla_widths = [Inches(1.8), Inches(1.5), Inches(1.5), Inches(1.7)]
    for r in sla_tbl.rows:
        for idx, w in enumerate(sla_widths):
            r.cells[idx].width = w

    sla_headers = ["Deal Type / Category", "Contract Value Range", "Partner Commission Rate", "Net Cash Payout per Deal"]
    for idx, h in enumerate(sla_headers):
        sla_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(sla_tbl.rows[0], is_header=True, bg_color="0B132B")

    sla_data = [
        ("Single Clinic Annual Plan", "₹9,999 / year", "15% Net Cash", "₹1,500 on verified closure"),
        ("Multi-Doctor Polyclinic", "₹45,000 to ₹1,50,000", "15% Net Cash", "₹6,750 to ₹22,500"),
        ("Hospital Enterprise White-Label", "₹10.0L to ₹18.5L", "12% Net Cash", "₹1,20,000 to ₹2,22,000"),
        ("Territory Master Franchise", "₹2.5L to ₹5.0L", "15% Net Cash", "₹37,500 to ₹75,000")
    ]

    for row_idx, data in enumerate(sla_data, start=1):
        for col_idx, text in enumerate(data):
            sla_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(sla_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(sla_tbl, color="CBD5E1", sz="4", val="single")

    add_callout(
        doc,
        "CHANNEL SLA DISCIPLINE: Commissions are disbursed within 5 business days of realized customer payment clearance. "
        "Partners are provided with dedicated co-branded marketing collateral, physical demo acrylic stands, and direct WhatsApp escalation to our "
        "onboarding engineering squad. Underperforming franchises that fail to activate at least 5 clinics per quarter forfeit exclusive territorial rights.",
        title="CHANNEL PARTNER GOVERNANCE & SLA",
        accent_hex="D97706",
        bg_hex="FFFBEB"
    )

    add_heading_2(doc, "8.4 Comprehensive 10-Point Competitive Matrix")
    add_body_p(
        doc,
        "The following matrix benchmarks Doctor Diary against legacy aggregators, digital Rx tools, and hospital information systems:"
    )

    # 10-Point Matrix Table
    m_tbl = doc.add_table(rows=11, cols=5)
    m_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    m_tbl.autofit = False
    m_widths = [Inches(1.8), Inches(1.2), Inches(1.2), Inches(1.2), Inches(1.2)]
    for r in m_tbl.rows:
        for idx, w in enumerate(m_widths):
            r.cells[idx].width = w

    m_headers = ["Key Feature / Capability", "Doctor Diary", "Practo / Ray", "HealthPlix", "Hospital HIS (Insta)"]
    for idx, h in enumerate(m_headers):
        m_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(m_tbl.rows[0], is_header=True, bg_color="0B132B")

    m_data = [
        ("0% Booking Commission", "YES (Contractual)", "NO (Charges 15-25%)", "YES", "YES"),
        ("100% Doctor Data Sovereignty", "YES (Isolated RLS)", "NO (Aggregated)", "PARTIAL", "YES (On-premise)"),
        ("Preserves Physical Paper Rx", "YES (Zero typing)", "NO (Complex EHR)", "NO (Forces typing)", "NO (Bloated screens)"),
        ("WhatsApp Native Patient Bot", "YES (Cloud API)", "NO (App download)", "PARTIAL (SMS)", "NO (SMS/Portal only)"),
        ("Real-Time Multi-Room Queue", "YES (Sub-100ms)", "PARTIAL (Slow poll)", "NO", "YES (Complex wiring)"),
        ("Smart TV Department TTS", "YES (Hindi & Eng)", "NO", "NO", "NO (Requires LED boards)"),
        ("PIN-Code Territory Locking", "YES (Guaranteed)", "NO (Competitor ads)", "NO", "NO"),
        ("Hospital IPD Surgical Funnel", "YES (Automated)", "NO", "NO", "PARTIAL (In-hospital only)"),
        ("ABDM M1, M2 & M3 Native", "YES (Embedded)", "PARTIAL (Extra fee)", "YES (E-Rx only)", "PARTIAL (Expensive module)"),
        ("Enterprise White-Label Buyout", "YES (Turnkey)", "NO (Locked SaaS)", "NO", "YES (Cost prohibitive)")
    ]

    for row_idx, data in enumerate(m_data, start=1):
        for col_idx, text in enumerate(data):
            m_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(m_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(m_tbl, color="CBD5E1", sz="4", val="single")

    add_heading_2(doc, "8.5 The Five Irreproducible Defensive Moats")
    add_bullet_p(doc, "We do not compete with doctors for patient relationships. Doctors know that their patient database will never be marketed to rival clinics, creating immense emotional and commercial loyalty.", bold_prefix="1. The Sovereignty Moat: ")
    add_bullet_p(doc, "By allowing doctors to write prescriptions on paper while digitizing queue tokens, WhatsApp reminders, and follow-ups, we bypass the single largest failure point of medical software: physician typing resistance.", bold_prefix="2. The Zero-Friction Workflow Moat: ")
    add_bullet_p(doc, "Our master franchise and field channel agreements lock down medical hubs district by district, establishing deep personal relationships with clinic receptionists and medical associations.", bold_prefix="3. The Ground Distribution Moat: ")
    add_bullet_p(doc, "As part of the Pratwi Solutions studio, Doctor Diary shares unified auth, cloud database architecture, and WhatsApp billing infrastructure with sister ventures (Shyam Auto, CA Enterprise, Kisan EUDR), slashing engineering maintenance overhead by 70%.", bold_prefix="4. The Shared Studio Kernel Moat: ")
    add_bullet_p(doc, "Our enterprise modules track the financial conversion of outpatient consults into tertiary surgical admissions, aligning our product directly with the bottom-line profitability of hospital CEOs.", bold_prefix="5. The Surgical IPD Funnel Moat: ")

    doc.add_page_break()
