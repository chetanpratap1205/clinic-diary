from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from .helpers import (
    set_cell_background, set_cell_margins, set_table_borders,
    add_header_banner, add_heading_2, add_heading_3,
    add_body_p, add_bullet_p, add_callout
)

def build_cover_and_memo(doc):
    # ── COVER PAGE ─────────────────────────────────────────────────────────────
    p_badge = doc.add_paragraph()
    p_badge.paragraph_format.space_before = Pt(36)
    p_badge.paragraph_format.space_after = Pt(8)
    r_badge = p_badge.add_run("PRATWI SOLUTIONS PVT. LTD.  ·  HEALTHCARE VENTURE STUDIO DIVISION")
    r_badge.bold = True
    r_badge.font.name = "Calibri"
    r_badge.font.size = Pt(11)
    r_badge.font.color.rgb = RGBColor(14, 165, 233)

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(8)
    p_title.paragraph_format.space_after = Pt(12)
    r_title = p_title.add_run("DOCTOR DIARY:\nENTERPRISE MASTER STRATEGIC REPORT & TECHNICAL DOSSIER")
    r_title.bold = True
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(24)
    r_title.font.color.rgb = RGBColor(11, 19, 43)

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(20)
    r_sub = p_sub.add_run(
        "A McKinsey-Grade Architectural Masterwork on Digitizing India's ₹63,000 Cr Outpatient Healthcare Sector:\n"
        "Ground Clinical Diagnostics, Bottom-Up Econometric Sizing (TAM/SAM/SOM), Multi-Tenant PostgreSQL RLS Blueprint, "
        "Ayushman Bharat Digital Mission (ABDM M1–M3) Integration, DPDP Act 2023 Compliance, and the High-Ticket B2B "
        "Enterprise Licensing Playbook (Hospital OPD-to-IPD Escalation, Multi-Doctor Polyclinics, and Territory Franchises)."
    )
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(11)
    r_sub.font.color.rgb = RGBColor(71, 85, 105)

    cov_tbl = doc.add_table(rows=7, cols=2)
    cov_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cov_tbl.autofit = False
    for r in cov_tbl.rows:
        r.cells[0].width = Inches(2.3)
        r.cells[1].width = Inches(4.4)

    meta_items = [
        ("Security Classification:", "STRICTLY CONFIDENTIAL // INSTITUTIONAL BOARD & CXO REVIEW"),
        ("Prepared By:", "Technical Co-Founder & Systems Architecture Group"),
        ("Corporate Entity:", "Pratwi Solutions Pvt. Ltd. (Shared-Kernel Venture Foundry)"),
        ("Commercial Proof Anchor:", "Pal Clinic, Pandri, Raipur, CG (Live Paying Commercial Deployment)"),
        ("Enterprise Alliance Vectors:", "Hospital Chains (Vishesh Jupiter), Telemedicine (Medyseva), Pharma/Labs (Notion/Nandani)"),
        ("Technology Stack Base:", "Next.js 16 SSR + Supabase PostgreSQL 15 (RLS) + WebSockets + PWA + WhatsApp Cloud"),
        ("Release Version & Timestamp:", "Enterprise Operational Master Release v2.8 (November 2026)")
    ]

    for idx, (label, val) in enumerate(meta_items):
        c0 = cov_tbl.cell(idx, 0)
        c1 = cov_tbl.cell(idx, 1)
        set_cell_background(c0, "F8FAFC")
        set_cell_background(c1, "FFFFFF")
        set_cell_margins(c0, top=90, bottom=90, left=130, right=130)
        set_cell_margins(c1, top=90, bottom=90, left=130, right=130)

        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_before = Pt(2)
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(label)
        r0.bold = True
        r0.font.name = "Calibri"
        r0.font.size = Pt(9)
        r0.font.color.rgb = RGBColor(15, 23, 42)

        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(val)
        r1.font.name = "Calibri"
        r1.font.size = Pt(9)
        r1.font.color.rgb = RGBColor(51, 65, 85)

    set_table_borders(cov_tbl, color="CBD5E1", sz="4", val="single")

    doc.add_page_break()

    # ── EXECUTIVE MEMORANDUM ──────────────────────────────────────────────────
    add_header_banner(
        doc,
        "Executive Memorandum: The Technical Co-Founder Thesis",
        "Strategic and architectural briefing on why horizontal micro-SaaS is dead in Indian healthcare and why high-ticket vertical infrastructure wins",
        category="INTERNAL STRATEGIC MEMORANDUM"
    )

    add_body_p(
        doc,
        "MEMORANDUM FOR THE BOARD OF DIRECTORS, VENTURE PARTNERS, AND ENTERPRISE CLIENTS",
        bold_prefix="TO: "
    )
    add_body_p(
        doc,
        "Technical Co-Founder & Principal Systems Architect, Pratwi Solutions Pvt. Ltd.",
        bold_prefix="FROM: "
    )
    add_body_p(
        doc,
        "Strategic Transformation of Doctor Diary from Micro-SaaS to India's Sovereign Outpatient OS",
        bold_prefix="SUBJECT: "
    )

    add_body_p(
        doc,
        "This master dossier establishes the definitive operational, technical, and commercial architecture of Doctor Diary. "
        "Over the past decade, venture-backed HealthTech in India has burned hundreds of millions of dollars attempting to force "
        "independent doctors into consumer-facing aggregator marketplaces (e.g., Practo, Lybrate, JustDial) or bloated horizontal EHRs. "
        "Every single one of these platforms encountered a wall of doctor resistance. Aggregators auctioned doctors' profile traffic to competitors, "
        "harvested patient phone numbers to pitch captive surgical procedures, and demanded 15% to 25% commissions. Meanwhile, horizontal EHRs "
        "demanded 10 to 15 clicks per prescription, grinding high-volume OPD clinics (40 to 80 patients per morning) to a dead halt. "
        "As a result, 90% of India's 500,000+ Outpatient Departments (OPD) retreated into paper registers and informal WhatsApp messages."
    )

    add_body_p(
        doc,
        "Doctor Diary was created as the structural, zero-friction antidote to this breakdown. Operating under an absolute "
        "100% Practice Sovereignty & 0% Commission guarantee, Doctor Diary never monetizes the doctor's patient data and never takes a percentage cut. "
        "We introduce a behavioral breakthrough: the doctor keeps writing on physical paper prescription pads as always. Our software takes care of "
        "everything else—real-time token dispatch, live WhatsApp queue sync, chronic recall automation, and National Health Authority (NHA) ABDM compliance."
    )

    add_body_p(
        doc,
        "Crucially, this dossier presents our decisive transition to High-Ticket Enterprise Licensing. While single-clinic SaaS (₹9,999/yr) establishes "
        "grassroots density, our primary economic engine is high-ticket B2B licensing (₹1.5 Lakhs to ₹18.5 Lakhs) targeting multi-doctor polyclinics, "
        "regional hospital OPD-to-IPD surgical escalation funnels, rural telemedicine networks (e.g., Medyseva 500+ Kendras), and pharma/lab alliances "
        "(e.g., Notion Pharma, Nandani Labs). By solving multi-doctor triage, in-house pharmacy leakage, and tertiary surgical referral capture, "
        "Doctor Diary delivers massive ROI to healthcare operators while achieving an 88%+ software gross margin."
    )

    add_callout(
        doc,
        "THE CO-FOUNDER CORE THESIS:\n"
        "India's 500,000+ OPD clinics cannot be digitized by consumer apps or desktop EHRs that slow down doctors. "
        "They can only be captured by an autonomous operating system that respects clinical speed (preserving physical paper Rx), "
        "runs on ubiquitous zero-barrier channels (WhatsApp + Dynamic QR), and monetizes high-ticket enterprise contracts "
        "(polyclinics, hospital surgical funnels, and territory franchises). "
        "Capturing merely 0.01% to 0.02% of this market delivers ₹13.32 Crore in recurring, cash-flow positive ARR within 36 months.",
        title="EXECUTIVE CORE THESIS",
        accent_hex="10B981",
        bg_hex="ECFDF5"
    )

    doc.add_page_break()
