from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from .helpers import (
    set_cell_background, set_table_borders, format_row,
    add_header_banner, add_heading_2, add_heading_3,
    add_body_p, add_bullet_p, add_callout
)

def build_financial_and_unit_economics(doc):
    add_header_banner(
        doc,
        "Section 7: Unit Economics & 5-Year Financial Forecast",
        "Auditable unit economics, 88%+ gross margins, customer acquisition dynamics, 5-year pro forma P&L, and institutional valuation expansion",
        category="SECTION 7: FINANCIAL PROJECTIONS"
    )

    add_heading_2(doc, "7.1 Granular Per-Clinic Unit Economics (Annual Sovereign Plan)")
    add_body_p(
        doc,
        "Doctor Diary's software economics are characterized by high upfront cash realizations and near-zero marginal cost "
        "of serving additional clinic tenants on our multi-tenant PostgreSQL RLS cloud kernel:"
    )

    # Unit Economics Breakdown Table
    ue_tbl = doc.add_table(rows=6, cols=3)
    ue_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    ue_tbl.autofit = False
    u_widths = [Inches(2.5), Inches(1.8), Inches(2.4)]
    for r in ue_tbl.rows:
        for idx, w in enumerate(u_widths):
            r.cells[idx].width = w

    u_headers = ["Unit Economics Line Item", "Per Clinic Value (INR)", "Underlying Drivers & Cost Mechanics"]
    for idx, h in enumerate(u_headers):
        ue_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(ue_tbl.rows[0], is_header=True, bg_color="0B132B")

    ue_data = [
        ("Gross Realized Revenue (Annual)", "₹9,999", "Upfront annual payment; GST included; PIN-code exclusivity locked."),
        ("Direct COGS: Multi-Tenant Cloud DB", "₹420 / year", "Supabase PostgreSQL 15+ & AWS compute amortized over scale."),
        ("Direct COGS: WhatsApp Business API", "₹650 / year", "Utility and service conversation rates via Meta Cloud Graph API."),
        ("Direct COGS: Laser Acrylic Starter Kit", "₹380 (One-Time)", "High-density laminated acrylic desk stand & express courier."),
        ("Total Direct Operating COGS", "₹1,450 / year", "14.5% total COGS; generates 85.5% Gross Margin in Year 1 (89.3% in Year 2+).")
    ]

    for row_idx, data in enumerate(ue_data, start=1):
        for col_idx, text in enumerate(data):
            ue_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(ue_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(ue_tbl, color="CBD5E1", sz="4", val="single")

    add_heading_2(doc, "7.2 Customer Acquisition Cost (CAC) & Lifetime Value (LTV)")
    add_body_p(
        doc,
        "By leveraging localized ground relationship selling and territory master franchises, Doctor Diary avoids the ruinous ad spend "
        "that plagues consumer startups. Our unit metrics dramatically exceed institutional venture benchmarks (LTV:CAC > 3.0x):"
    )
    add_bullet_p(doc, "₹1,800 to ₹2,400 per activated clinic (inclusive of field agent incentive, demo kit, and on-site setup demo).", bold_prefix="Blended Single-Clinic CAC: ")
    add_bullet_p(doc, "3.8 years average clinical lifespan (given zero churn once historical patient records and tokens are integrated) × ₹8,549 net margin = ₹32,486.", bold_prefix="Clinic Lifetime Value (LTV): ")
    add_bullet_p(doc, "13.5x for Single Clinics; >18.0x for Enterprise Polyclinics and Corporate Hospital Contracts.", bold_prefix="LTV : CAC Ratio: ")
    add_bullet_p(doc, "2.8 months. The entire acquisition and onboarding cost is fully recouped in the first quarter of clinic operation.", bold_prefix="Payback Horizon: ")

    add_heading_2(doc, "7.3 Five-Year Pro Forma Financial Forecast (FY27 to FY31)")
    add_body_p(
        doc,
        "The following multi-year model captures our aggressive yet disciplined scaling across core regional hubs and corporate accounts:"
    )

    # 5-Year P&L Table
    pnl_tbl = doc.add_table(rows=11, cols=6)
    pnl_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    pnl_tbl.autofit = False
    pnl_widths = [Inches(2.1), Inches(0.9), Inches(0.9), Inches(0.9), Inches(0.9), Inches(1.0)]
    for r in pnl_tbl.rows:
        for idx, w in enumerate(pnl_widths):
            r.cells[idx].width = w

    pnl_headers = ["Line Item (INR Lakhs)", "FY27", "FY28", "FY29", "FY30", "FY31"]
    for idx, h in enumerate(pnl_headers):
        pnl_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(pnl_tbl.rows[0], is_header=True, bg_color="0B132B")

    pnl_data = [
        ("Active Solo Clinics", "250", "950", "2,500", "5,200", "9,800"),
        ("Enterprise Polyclinics", "15", "65", "250", "580", "1,150"),
        ("Corporate Hospital Accounts", "2", "6", "18", "38", "75"),
        ("Gross Revenue: Solo SaaS", "₹25.0L", "₹95.0L", "₹250.0L", "₹520.0L", "₹980.0L"),
        ("Gross Revenue: Polyclinic Suite", "₹12.7L", "₹55.2L", "₹212.5L", "₹493.0L", "₹977.5L"),
        ("Gross Revenue: Hospital Buyouts", "₹25.0L", "₹75.0L", "₹225.0L", "₹475.0L", "₹937.5L"),
        ("Total Gross Realized Revenue", "₹62.7L", "₹225.2L", "₹687.5L", "₹1,488.0L", "₹2,895.0L"),
        ("Cost of Goods Sold (COGS)", "₹8.8L", "₹27.0L", "₹79.0L", "₹163.6L", "₹304.0L"),
        ("Gross Profit", "₹53.9L (86%)", "₹198.2L (88%)", "₹608.5L (88%)", "₹1,324.4L (89%)", "₹2,591.0L (89%)"),
        ("Operating EBITDA", "₹18.5L (29%)", "₹95.6L (42%)", "₹385.0L (56%)", "₹892.8L (60%)", "₹1,823.8L (63%)")
    ]

    for row_idx, data in enumerate(pnl_data, start=1):
        for col_idx, text in enumerate(data):
            pnl_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(pnl_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(pnl_tbl, color="CBD5E1", sz="4", val="single")

    add_heading_2(doc, "7.4 Valuation Multiple Expansion & Institutional Exit Scenarios")
    add_body_p(
        doc,
        "In enterprise software markets, outsourced IT services trade at 2.0x to 2.5x revenue, while proprietary multi-tenant healthcare SaaS "
        "command institutional multiples of 8.0x to 12.0x ARR. By FY29, with ₹6.87 Crore to ₹13.32 Crore in ARR and 56% to 65% EBITDA margins, "
        "Doctor Diary will command an institutional enterprise valuation of ₹65 Crore to ₹110 Crore ($8M–$13M USD)."
    )

    add_callout(
        doc,
        "STRATEGIC ACQUISITION TARGETS:\n"
        "• Hospital Conglomerates (Apollo Hospitals, Manipal Hospitals, Jupiter Hospitals): Acquiring Doctor Diary to secure peripheral outpatient referral funnels.\n"
        "• HealthTech Marketplaces (Tata 1mg, PharmEasy): Acquiring Doctor Diary to gain direct prescription and diagnostic lab ordering access.\n"
        "• Global Practice Management Software (Epic, Cerner, Dedalus): Acquiring Doctor Diary as their turnkey Indian emerging-market Tier-2 operating engine.",
        title="EXIT SCENARIOS & VALUATION UPSIDE",
        accent_hex="0EA5E9",
        bg_hex="F0F9FF"
    )

    doc.add_page_break()
