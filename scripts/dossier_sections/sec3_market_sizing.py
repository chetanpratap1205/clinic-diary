from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from .helpers import (
    set_cell_background, set_table_borders, format_row,
    add_header_banner, add_heading_2, add_heading_3,
    add_body_p, add_bullet_p, add_callout
)

def build_market_sizing(doc):
    add_header_banner(
        doc,
        "Section 2: Econometric Market Sizing — TAM, SAM, SOM",
        "Rigorous, auditable top-down and bottom-up market sizing across outpatient clinical healthcare in India",
        category="SECTION 2: MARKET SIZING"
    )

    add_heading_2(doc, "2.1 Top-Down Macro Landscape: India's HealthTech Expansion")
    add_body_p(
        doc,
        "The overall Indian healthcare industry is expanding at a compound annual growth rate (CAGR) of 16.5%, driven by rising per-capita income, "
        "expanding health insurance penetration (Ayushman Bharat PMJAY and private TPAs), and an escalating burden of chronic non-communicable diseases "
        "(diabetes, hypertension, cardiovascular conditions). By 2027, the market is forecasted to exceed $610 Billion. "
        "Within this macro healthcare expenditure, Outpatient Healthcare Automation & HealthTech Software accounts for a "
        "Total Addressable Market of ₹63,000 Crore ($7.8 Billion), compounding at 18.2% annually."
    )

    add_heading_2(doc, "2.2 Bottom-Up Econometric Sizing: Provider Unit Count & Value Realization")
    add_body_p(
        doc,
        "To provide institutional investors and board members with an unassailable, audit-ready valuation baseline, our market sizing "
        "is built bottom-up from verified government databases (National Medical Commission, Ministry of Health and Family Welfare, "
        "and State Directorate of Health Services registrations):"
    )

    # TAM Detailed Table
    tam_tbl = doc.add_table(rows=6, cols=5)
    tam_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tam_tbl.autofit = False
    t_widths = [Inches(1.8), Inches(1.1), Inches(1.2), Inches(1.3), Inches(1.3)]
    for r in tam_tbl.rows:
        for idx, w in enumerate(t_widths):
            r.cells[idx].width = w

    t_headers = ["Provider Class", "Physical Units in India", "Avg Daily Consults", "Annual SaaS Potential", "Gross Transaction Flow"]
    for idx, h in enumerate(t_headers):
        tam_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(tam_tbl.rows[0], is_header=True, bg_color="0B132B")

    tam_data = [
        ("Independent Solo Clinics", "500,000 practices", "35–70 / day", "₹1,250 Cr (at ₹25k/yr)", "₹32,000 Cr OPD Fees"),
        ("Multi-Doctor Polyclinics (4–15 drs)", "45,000 facilities", "150–400 / day", "₹675 Cr (at ₹1.5L/yr)", "₹18,500 Cr OPD Fees"),
        ("Nursing Homes & Secondary Hospitals", "25,000 facilities", "200–800 / day", "₹1,250 Cr (at ₹5.0L/yr)", "₹12,000 Cr IPD/OPD GMV"),
        ("Rural Telemedicine Kendras (Assisted)", "35,000 centers", "10–25 / day", "₹210 Cr (at ₹60k/yr)", "₹3,500 Cr Consult Volume"),
        ("Diagnostic Labs & Pharma Retailers", "120,000 centers", "50–150 tests/day", "₹720 Cr (at ₹60k/yr)", "₹16,000 Cr Lab/Rx GMV")
    ]

    for row_idx, data in enumerate(tam_data, start=1):
        for col_idx, text in enumerate(data):
            tam_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(tam_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(tam_tbl, color="CBD5E1", sz="4", val="single")

    add_body_p(
        doc,
        "TOTAL CLINICAL OUTPATIENT TAM: ₹4,105 Crore in pure software subscription potential + ₹82,000 Crore in enabled clinical transaction volume.",
        bold_prefix="CONSOLIDATED BOTTOM-UP TAM: ",
        space_after=8
    )

    add_heading_2(doc, "2.3 Serviceable Addressable Market (SAM): The Tier-2 & Tier-3 Medical Epicenter")
    add_body_p(
        doc,
        "Tier-1 metropolitan areas suffer from severe customer acquisition friction, aggressive venture-funded sales teams, and saturated hospital "
        "networks. In stark contrast, Tier-2 and Tier-3 urban clusters represent the high-margin heartland of Indian private healthcare. "
        "Cities such as Raipur, Bilaspur, Indore, Bhopal, Nagpur, Jabalpur, Patna, Ranchi, Varanasi, Lucknow, and Jaipur feature dense medical corridors "
        "where 60% of clinicians operate in independent chambers or mid-sized polyclinics without modern software."
    )

    add_bullet_p(doc, "120,000 organized private standalone clinics operating with >25 daily consultations.", bold_prefix="SAM Solo Clinics: ")
    add_bullet_p(doc, "22,000 multi-specialty polyclinics actively seeking operational centralization and staff management.", bold_prefix="SAM Polyclinics: ")
    add_bullet_p(doc, "10,000 regional secondary care hospitals & nursing homes needing OPD queue and IPD escalation tools.", bold_prefix="SAM Hospital OPDs: ")
    add_bullet_p(doc, "₹1,850 Crore in annual addressable software licensing + recurring AMC annuity.", bold_prefix="SAM Financial Value: ")

    add_heading_2(doc, "2.4 Serviceable Obtainable Market (SOM): 36-Month Milestone Execution")
    add_body_p(
        doc,
        "Our 36-month execution goal is explicitly mapped to geographic domination across four contiguous regional corridors "
        "(Chhattisgarh, Madhya Pradesh, Vidarbha, and Western Odisha), coupled with key institutional corporate buyouts:"
    )

    # SOM Detailed Table
    som_tbl = doc.add_table(rows=6, cols=4)
    som_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    som_tbl.autofit = False
    s_widths = [Inches(2.2), Inches(1.3), Inches(1.6), Inches(1.6)]
    for r in som_tbl.rows:
        for idx, w in enumerate(s_widths):
            r.cells[idx].width = w

    s_headers = ["Market Deployment Segment", "36-Month Target Units", "Realized Unit Pricing (INR)", "Annual Realized ARR (INR)"]
    for idx, h in enumerate(s_headers):
        som_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(som_tbl.rows[0], is_header=True, bg_color="0B132B")

    som_data = [
        ("Tier-2/3 Standalone Clinics", "2,500 active clinics", "₹9,999 / year (Sovereign)", "₹2.50 Crore"),
        ("Multi-Doctor Regional Polyclinics", "250 polyclinics", "₹85,000 / year (Enterprise)", "₹2.12 Crore"),
        ("Corporate White-Label Deployments", "18 hospital networks", "₹12,50,000 (Upfront + AMC)", "₹4.50 Crore"),
        ("Rural Telemedicine Networks (e.g., Medyseva)", "3 networks (1,200 hubs)", "₹35,00,000 (License package)", "₹4.20 Crore"),
        ("Hardware Starter Kits & Branded Stands", "3,500 units deployed", "₹1,999 / kit gross realization", "₹0.70 Crore")
    ]

    for row_idx, data in enumerate(som_data, start=1):
        for col_idx, text in enumerate(data):
            som_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(som_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(som_tbl, color="CBD5E1", sz="4", val="single")

    add_callout(
        doc,
        "SOM CONSOLIDATED TARGET: Capturing merely 0.012% of India's outpatient provider universe yields ₹13.32 Crore in highly profitable ARR. "
        "Because our architecture operates on an 88%+ gross margin, this generates over ₹8.65 Crore in annual operational EBITDA, "
        "proving that venture profitability does not require unsustainable customer acquisition burn.",
        title="AUDITABLE SOM MILESTONE",
        accent_hex="10B981",
        bg_hex="ECFDF5"
    )

    doc.add_page_break()
