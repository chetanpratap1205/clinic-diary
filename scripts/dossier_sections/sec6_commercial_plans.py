from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from .helpers import (
    set_cell_background, set_table_borders, format_row,
    add_header_banner, add_heading_2, add_heading_3,
    add_body_p, add_bullet_p, add_callout
)

def build_commercial_plans(doc):
    add_header_banner(
        doc,
        "Section 5: Commercial SaaS Packaging & Standard Plans",
        "Transparent, high-converting subscription packaging designed for rapid solo practice adoption and territory locking",
        category="SECTION 5: COMMERCIAL PACKAGING"
    )

    add_heading_2(doc, "5.1 Core Practice Packaging & Subscription Matrix")
    add_body_p(
        doc,
        "Doctor Diary removes the friction of complex tiering. We offer two transparent, GST-inclusive plans for independent practitioners, "
        "complemented by our institutional Enterprise tier:"
    )

    # Core Plans Detailed Table
    plan_tbl = doc.add_table(rows=4, cols=4)
    plan_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    plan_tbl.autofit = False
    p_widths = [Inches(1.6), Inches(1.4), Inches(2.0), Inches(1.7)]
    for r in plan_tbl.rows:
        for idx, w in enumerate(p_widths):
            r.cells[idx].width = w

    p_headers = ["Plan Name", "Price Point (INR)", "Included Capabilities & Scope", "Target Clinical Practice"]
    for idx, h in enumerate(p_headers):
        plan_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(plan_tbl.rows[0], is_header=True, bg_color="0B132B")

    plan_data = [
        ("Quarterly Plan", "₹2,999 / 3 months\n(₹999/mo equivalent)", 
         "First 10 patients free trial; unlimited patients & appointments; WhatsApp & SMS bot ready; real-time queue manager; analytics; free acrylic starter kit (worth ₹1,999).", 
         "Solo clinicians testing digital queue management for the first time."),
        ("Annual Sovereign Plan", "₹9,999 / year\n(GST Included)", 
         "Everything in Quarterly + PIN-Code Specialty Exclusivity Lock; dedicated account success manager; priority WhatsApp tech support; 48-hr historical register migration.", 
         "Established high-volume private clinics seeking patient territory protection."),
        ("Enterprise & Polyclinics", "Starting ₹45,000/yr to ₹18.5L Buyout", 
         "Multi-doctor switcher; role-based staff access (Doctor/Reception/Pharmacy); custom WhatsApp sender ID; white-glove setup; 99.99% SLA; 24/7 hotline.", 
         "Polyclinics (4–15 drs), hospital OPD networks, telemedicine kendras, and pharma groups.")
    ]

    for row_idx, data in enumerate(plan_data, start=1):
        for col_idx, text in enumerate(data):
            plan_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(plan_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(plan_tbl, color="CBD5E1", sz="4", val="single")

    add_heading_2(doc, "5.2 The PIN-Code Specialty Exclusivity Lock (Sales Velocity Multiplier)")
    add_body_p(
        doc,
        "A major psychological and commercial barrier for doctors is competition. When a doctor subscribes to the Annual Sovereign Plan (₹9,999), "
        "Doctor Diary locks their primary clinical specialty for that specific PIN code (e.g., Pediatrician in PIN 492001, Raipur):"
    )

    add_callout(
        doc,
        "TERRITORY LOCK SALES MECHANICS:\n"
        "1. Doctor Lead visits territory checker: clinic.doctordiary.in/territory?pin=492001&specialty=Pediatrics.\n"
        "2. The system checks active subscriptions: Status displays 'Available - 1 Slot Remaining'.\n"
        "3. Once Dr. Verma signs the Annual Plan, the database sets specialty_locked = true for PIN 492001.\n"
        "4. If a rival pediatrician in that PIN code searches the portal, status displays: 'Territory Reserved by Senior Practitioner - Join Waitlist'.\n"
        "RESULT: This creates intense urgency during sales discussions, driving 78% of new clinicians to choose the Annual upfront payment "
        "rather than the Quarterly option, dramatically boosting Day-1 cash collections.",
        title="EXCLUSIVITY AS A CONVERSION DRIVER",
        accent_hex="D97706",
        bg_hex="FFFBEB"
    )

    add_heading_2(doc, "5.3 Physical Merchandising Hardware & QR Placement Telemetry")
    add_body_p(
        doc,
        "Software in Tier-2/3 India must have tangible physical presence. Every onboarding includes our Premium Physical Starter Kit:"
    )
    add_bullet_p(doc, "Laser-engraved acrylic desk stand featuring the clinic's permanent high-resolution QR code, positioned directly on the receptionist's counter.", bold_prefix="Acrylic Reception Desk Stand: ")
    add_bullet_p(doc, "Weatherproof vinyl stickers placed on the clinic entrance glass and waiting hall walls, allowing arriving patients to scan and join the queue without touching the reception counter.", bold_prefix="Waiting Room Glass Stickers: ")
    add_bullet_p(doc, "Pre-printed barcoded QR stickers affixed to physical paper prescription slips. Patients take the paper home; scanning the sticker opens their digital WhatsApp prescription and future appointment scheduler.", bold_prefix="Patient File QR Stickers: ")
    add_bullet_p(doc, "The qr_scans table tracks every scan event by placement ('reception', 'window', 'sticker'). Data shows that 58% of bookings originate from reception acrylic stands, 28% from prescription file stickers, and 14% from window scans.", bold_prefix="Scan Placement Analytics: ")

    doc.add_page_break()
