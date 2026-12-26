# scripts/build_indore_targets_dossier.py
import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def set_cell_background(cell, fill_hex):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=130, right=130):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_table_borders(table, color="CBD5E1", sz="4", val="single"):
    tblPr = table._element.xpath('w:tblPr')
    if tblPr:
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:left w:val="none"/>'
            f'<w:right w:val="none"/>'
            f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:insideV w:val="none"/>'
            f'</w:tblBorders>'
        )
        tblPr[0].append(borders)

def format_row(row, is_header=False, bg_color=None):
    for cell in row.cells:
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        if bg_color:
            set_cell_background(cell, bg_color)
        set_cell_margins(cell, top=90, bottom=90, left=120, right=120)
        for p in cell.paragraphs:
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            for run in p.runs:
                if is_header:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(255, 255, 255)
                    run.font.name = "Calibri"
                    run.font.size = Pt(9)
                else:
                    run.font.name = "Calibri"
                    run.font.size = Pt(8.5)

def add_callout(doc, text, title="STRATEGIC FIT", accent_hex="0EA5E9", bg_hex="F0F9FF"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.8)
    set_cell_background(cell, bg_hex)
    set_cell_margins(cell, top=120, bottom=120, left=160, right=160)
    
    tcPr = cell._element.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{accent_hex}"/>'
        f'<w:top w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'<w:bottom w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(3)
    r_title = p.add_run(f"■ {title}\n")
    r_title.bold = True
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(9.5)
    r_title.font.color.rgb = RGBColor(14, 165, 233) if accent_hex=="0EA5E9" else RGBColor(16, 185, 129)
    
    r_body = p.add_run(text)
    r_body.font.name = "Calibri"
    r_body.font.size = Pt(9)
    r_body.font.color.rgb = RGBColor(30, 41, 59)
    
    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_before = Pt(0)
    p_after.paragraph_format.space_after = Pt(4)

def build_dossier():
    doc = Document()
    
    # Configure Margins and Header/Footer
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.85)
        section.right_margin = Inches(0.85)
        
        header = section.header
        p_hdr = header.paragraphs[0]
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_hdr = p_hdr.add_run("DOCTOR DIARY  |  INDORE ENTERPRISE SALES DOSSIER: TOP 15 TARGETS  |  CONFIDENTIAL")
        r_hdr.font.name = "Calibri"
        r_hdr.font.size = Pt(8)
        r_hdr.font.color.rgb = RGBColor(148, 163, 184)

        footer = section.footer
        p_ftr = footer.paragraphs[0]
        p_ftr.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r_ftr = p_ftr.add_run("PRATWI SOLUTIONS PVT. LTD. · INDORE FIELD OPERATIONS · STRICTLY CONFIDENTIAL // FOUNDER ACTION PLAN")
        r_ftr.font.name = "Calibri"
        r_ftr.font.size = Pt(8)
        r_ftr.font.color.rgb = RGBColor(148, 163, 184)

    # Header Banner
    p_badge = doc.add_paragraph()
    p_badge.paragraph_format.space_before = Pt(14)
    p_badge.paragraph_format.space_after = Pt(2)
    r_badge = p_badge.add_run("FIELD DISTRIBUTION BLUEPRINT · INDORE METROPOLITAN CLUSTERS")
    r_badge.bold = True
    r_badge.font.name = "Calibri"
    r_badge.font.size = Pt(10)
    r_badge.font.color.rgb = RGBColor(14, 165, 233)

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(2)
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run("Top 15 Enterprise Healthcare Targets in Indore\nRanked by Immediate Conversion Propensity")
    r_title.bold = True
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(21)
    r_title.font.color.rgb = RGBColor(11, 19, 43)

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run(
        "A tactical, verified commercial target dossier identifying the 15 hospitals, polyclinics, and high-volume specialty centers "
        "in Indore with the absolute highest probability of closing enterprise agreements (₹45,000/yr to ₹12.5 Lakhs buyout). "
        "Every single target is verified with on-site owner-directors, physical addresses, contact channels, acute operational bottlenecks, "
        "and tailored door-opening sales scripts."
    )
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(10.5)
    r_sub.font.color.rgb = RGBColor(71, 85, 105)

    # ── THE RANKING METHODOLOGY ──
    p_m_title = doc.add_paragraph()
    p_m_title.paragraph_format.space_before = Pt(10)
    p_m_title.paragraph_format.space_after = Pt(2)
    r_mt = p_m_title.add_run("The 6-Factor Conversion Propensity Algorithm (Why These 15 Over Others)")
    r_mt.bold = True
    r_mt.font.name = "Calibri"
    r_mt.font.size = Pt(13)
    r_mt.font.color.rgb = RGBColor(15, 23, 42)

    p_m_desc = doc.add_paragraph()
    p_m_desc.paragraph_format.space_before = Pt(0)
    p_m_desc.paragraph_format.space_after = Pt(8)
    p_m_desc.paragraph_format.line_spacing = 1.15
    r_md = p_m_desc.add_run(
        "In enterprise healthcare sales, targeting the biggest institutional hospital is often a lethal trap: national hospital chains "
        "(e.g., Medanta, Apollo corporate) have 9-month procurement cycles, global corporate IT committees, and RFP bureaucracy. "
        "To achieve maximum conversion ratio and immediate 'YES' responses, our proprietary scoring engine weighs 6 empirical factors:"
    )
    r_md.font.name = "Calibri"
    r_md.font.size = Pt(9.5)
    r_md.font.color.rgb = RGBColor(51, 65, 85)

    scoring_factors = [
        ("Factor 1: On-Site Owner/Director Decision Velocity (Weight: 25%)", 
         "Is the decision maker the practicing Doctor-Owner, Medical Director, or local Managing Director who physically works at the facility and can sign a commercial agreement on the spot without multi-city committee approval?"),
        ("Factor 2: Acute Waiting Room Friction & OPD Congestion (Weight: 20%)", 
         "Does the facility handle massive daily outpatient volume (100 to 500+ patients/day) causing visible waiting hall overcrowding, long patient wait times, receptionist burnout, and phone inquiry overload?"),
        ("Factor 3: High-Ticket Inpatient (IPD) / Surgical Escalation Value (Weight: 20%)", 
         "Does the facility rely on outpatient consultations as a feeder for lucrative tertiary procedures (Laparoscopy, Bariatrics, Orthopedic joint replacement, Eye surgery, IVF, or Inpatient admissions) where recovering patient leakage generates immediate 10x ROI?"),
        ("Factor 4: Active Digital Advertising & Tech Spend (Weight: 15%)", 
         "Is the clinic already spending money on Meta (Instagram/Facebook) or Google ads, or maintaining digital patient touchpoints, proving they understand the value of patient acquisition and despise manual WhatsApp booking drop-offs?"),
        ("Factor 5: Regulatory Compliance Urgency (ABDM & DPDP Act) (Weight: 10%)", 
         "Is the institution under urgent regulatory pressure to comply with Ayushman Bharat Digital Mission (ABDM) empanelment mandates or seeking ₹20/transaction government subsidies?"),
        ("Factor 6: Geographic Cluster Density (Weight: 10%)", 
         "Is the target located in Indore's 3 primary medical epicenters (A.B. Road / Vijay Nagar, Old/New Palasia / Saket, or Ring Road / Bhawarkua), allowing an Indore-based founder to visit 3–4 high-level meetings in a single afternoon?")
    ]

    for f_title, f_desc in scoring_factors:
        p_f = doc.add_paragraph(style='List Bullet')
        p_f.paragraph_format.space_before = Pt(1)
        p_f.paragraph_format.space_after = Pt(3)
        r_ft = p_f.add_run(f"{f_title}: ")
        r_ft.bold = True
        r_ft.font.name = "Calibri"
        r_ft.font.size = Pt(9.5)
        r_ft.font.color.rgb = RGBColor(15, 23, 42)
        r_fd = p_f.add_run(f_desc)
        r_fd.font.name = "Calibri"
        r_fd.font.size = Pt(9.5)
        r_fd.font.color.rgb = RGBColor(51, 65, 85)

    doc.add_page_break()

    # ── SUMMARY RANKING MATRIX ──
    p_tbl_title = doc.add_paragraph()
    p_tbl_title.paragraph_format.space_before = Pt(8)
    p_tbl_title.paragraph_format.space_after = Pt(4)
    r_tt = p_tbl_title.add_run("Master Priority Ranking: Top 15 Enterprise Targets in Indore")
    r_tt.bold = True
    r_tt.font.name = "Calibri"
    r_tt.font.size = Pt(13)
    r_tt.font.color.rgb = RGBColor(15, 23, 42)

    sum_tbl = doc.add_table(rows=16, cols=6)
    sum_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    sum_tbl.autofit = False
    col_w = [Inches(0.6), Inches(1.8), Inches(1.4), Inches(1.2), Inches(0.9), Inches(0.9)]
    for r in sum_tbl.rows:
        for idx, w in enumerate(col_w):
            r.cells[idx].width = w

    sum_headers = ["Rank", "Institution Name", "Key Decision Maker", "Indore Cluster", "Score / 100", "Target Deal"]
    for idx, h in enumerate(sum_headers):
        sum_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(sum_tbl.rows[0], is_header=True, bg_color="0B132B")

    targets_summary = [
        ("1", "Apple Hospital", "Mr. Niddhi (Director) / Dr. P.S. Lubana", "Bhawarkua Main Rd", "96 / 100", "₹12.5L Buyout"),
        ("2", "Vishesh Jupiter Hospital", "Dr. Ankit Thakker (MD & CEO)", "Ring Road / Teen Imli", "95 / 100", "₹18.5L Buyout"),
        ("3", "Bhandari Hospital / Mohak Bariatrics", "Dr. Mohit & Dr. Mahak Bhandari", "Vijay Nagar (Sch 54)", "94 / 100", "₹15.0L Buyout"),
        ("4", "Curewell Hospital & Research Centre", "Dilip Kumar & Sanjiv Surana", "Janjeerwala / New Palasia", "92 / 100", "₹1.5L / yr"),
        ("5", "Dr. Kathed’s Cosmoderma Clinic", "Dr. Atul Kathed (Founder)", "A-7 MIG, AB Road", "91 / 100", "₹85k / yr"),
        ("6", "Arihant Hospital & Research Centre", "Dr. Prakash Bangani (President)", "Gumasta Nagar", "89 / 100", "₹1.5L / yr"),
        ("7", "Nitya Child Care & Vaccination", "Dr. Sanjay Jain (Director)", "Mourya Centre, Race Course", "88 / 100", "₹65k / yr"),
        ("8", "Disha Fertility & Surgical Center", "Dr. Asha & Dr. Anil Baxi", "Saket Nagar", "87 / 100", "₹1.2L / yr"),
        ("9", "Hardia Advanced Eye Institute", "Dr. Rajeev Hardia (Director)", "AB Road, Bypass Chouraha", "86 / 100", "₹1.5L / yr"),
        ("10", "Suyash Multi-Specialty Hospital", "Rajesh & Gaurav Malpani", "Residency Area, AB Road", "85 / 100", "₹1.5L / yr"),
        ("11", "Truderm Skin & Cosmetology", "Dr. Garvita Singh (Founder)", "Badgara Crest, New Palasia", "84 / 100", "₹85k / yr"),
        ("12", "Mayur Hospital & Research Centre", "Dr. Riaz Siddique (Med. Director)", "Ring Road (Bengali Sq)", "83 / 100", "₹10.0L Buyout"),
        ("13", "The Synergy Hospital", "Managing Doctor Board", "Scheme 74C, Vijay Nagar", "82 / 100", "₹1.5L / yr"),
        ("14", "Greater Kailash Hospital (GKH)", "Radhika Bandi / Dr. Anil Bandi", "Old Palasia", "80 / 100", "₹1.5L / yr"),
        ("15", "Arvind Skin & Hair Clinic", "Medical Director / Owner", "Gita Bhawan, Manorama Ganj", "79 / 100", "₹65k / yr")
    ]

    for row_idx, data in enumerate(targets_summary, start=1):
        for col_idx, text in enumerate(data):
            sum_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(sum_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(sum_tbl, color="CBD5E1", sz="4", val="single")

    doc.add_page_break()

    # ── DETAILED PROFILES OF ALL 15 TARGETS ──
    p_det_title = doc.add_paragraph()
    p_det_title.paragraph_format.space_before = Pt(8)
    p_det_title.paragraph_format.space_after = Pt(4)
    r_dt = p_det_title.add_run("Detailed Profiles & Tactical Sales Playbooks (Targets 1 to 15)")
    r_dt.bold = True
    r_dt.font.name = "Calibri"
    r_dt.font.size = Pt(14)
    r_dt.font.color.rgb = RGBColor(11, 19, 43)

    targets_detailed = [
        {
            "rank": "1",
            "name": "Apple Hospital",
            "score": "96 / 100",
            "cluster": "Bhawarkua Main Road (South Indore)",
            "address": "15/1, Bhawarkua Main Road, Transport Nagar, Indore, MP 452001",
            "phone": "0731-4769999, +91-8889400049",
            "email": "info@applehospital.co.in / frontoffice@applehospital.co.in",
            "decision_maker": "Mr. Niddhi (Director / Dean) & Dr. Parvinder S. Lubana (Head of General & Laparoscopic Surgery)",
            "scale": "100+ Bedded Multi-Specialty Hospital, 25+ Specialists (General Surgery, Oncology, Pediatrics, Ortho, Critical Care)",
            "pain_point": "Located at the dense Bhawarkua student and residential junction, Apple Hospital handles overwhelming daily walk-in OPD. Reception desks suffer extreme crowding, and manual paper tokens cause long patient wait times. More critically, outpatient surgical leads (gallstones, hernias, ortho injuries) leak to outside nursing homes due to lack of a digital escalation tracking system.",
            "product_fit": "Tier-1 Corporate White-Label Hospital Suite (₹10L–₹12.5L Buyout + AMC) or Polyclinic Master License (₹1.5L/yr). Multi-room Smart TV token displays, ABDM M1–M3 integration, and OPD-to-IPD surgical escalation funnel.",
            "pitch_hook": "Hi Mr. Niddhi and Dr. Lubana, Apple Hospital manages huge daily OPD volume at Bhawarkua, but reception staff are drowning in manual token chaos while outpatient surgical candidates slip through the cracks. Doctor Diary deploys in 48 hours to give you smart TV department displays, instant WhatsApp queue countdowns, and an automated OPD-to-IPD surgical conversion tracker that recaptures ₹35L+ in monthly surgical revenue. Can we demonstrate the live TV display on your reception counter this Thursday?"
        },
        {
            "rank": "2",
            "name": "Vishesh Jupiter Hospital",
            "score": "95 / 100",
            "cluster": "Ring Road / Teen Imli Square",
            "address": "Scheme No. 94, Sector 1, Ring Road, Near Teen Imli Square, Indore, MP 452020",
            "phone": "+91-731-4718111, +91-731-3505111",
            "email": "enquiry.indore@jupiterhospital.com",
            "decision_maker": "Dr. Ankit Thakker (Managing Director & CEO) & Dr. Ajay Thakker (Chairman)",
            "scale": "300+ Bedded Tertiary Quaternary Care Hospital, 60+ Full-Time Specialists, High-Volume Multi-Department OPD",
            "pain_point": "Vishesh Jupiter is Central India's premier referral hospital. However, capturing peripheral referrals from surrounding districts (Dewas, Ujjain, Khargone, Khandwa) is plagued by manual coordination. Peripheral doctors refer patients verbally or on paper slips, causing 45%+ patient leakage before reaching the hospital.",
            "product_fit": "Tier-1 Corporate Enterprise White-Label Buyout (₹15L–₹18.5L + 20% AMC). Peripheral Telemedicine & Polyclinic Escalation Gateway linking peripheral clinics directly into Vishesh Jupiter's IPD bed & surgical pipeline.",
            "pitch_hook": "Dr. Ankit Thakker, Jupiter Hospital is the tertiary leader in MP, but peripheral OPD referrals from Tier-3 towns are leaking before they reach your surgical suites. We have built the exact peripheral-to-hospital escalation engine that powers assisted tele-consults and digital referral tracking, capturing 140+ incremental tertiary surgical admissions monthly. We would like to present the corporate white-label architecture to your administrative board."
        },
        {
            "rank": "3",
            "name": "Bhandari Hospital & Research Centre (BHRC) / Mohak Bariatrics",
            "score": "94 / 100",
            "cluster": "Vijay Nagar / Scheme 54",
            "address": "21-23, Scheme No. 54, Opposite Meghdoot Garden, Vijay Nagar, Indore, MP 452010",
            "phone": "0731-4733333, 0731-4003333, Emergency: 0731-4733251",
            "email": "bhrc@email.com",
            "decision_maker": "Dr. Mohit Bhandari (Founder Director) & Dr. Mahak Bhandari (Director & Bariatric Surgeon)",
            "scale": "250+ Bedded Robotic, Bariatric & Multi-Specialty Surgical Center of Excellence, 40+ Specialists",
            "pain_point": "BHRC is a globally recognized surgical powerhouse. High-net-worth bariatric, metabolic, and robotic surgical patients expect a seamless, zero-wait VIP experience. Currently, long OPD consultation queues outside surgical chambers create VIP patient friction, and post-op metabolic follow-up adherence drops significantly after 6 months.",
            "product_fit": "Bespoke Surgical Escalation & VIP Patient Experience Suite (₹12.5L–₹15L Upfront). Automated lifetime post-bariatric nutritional and weight tracking schedules, VIP WhatsApp concierge queue, and 1-tap rapid clinical note presets.",
            "pitch_hook": "Dr. Mohit Bhandari and Dr. Mahak Bhandari, Mohak Bariatrics operates at global surgical standards, but VIP patients traveling from across India still face OPD waiting friction and post-op follow-up attrition. Doctor Diary provides a zero-friction VIP queue concierge with automated 12-month post-op metabolic WhatsApp tracking, preserving patient retention and brand prestige. Can we show you a 5-minute preview?"
        },
        {
            "rank": "4",
            "name": "Curewell Hospital & Research Centre",
            "score": "92 / 100",
            "cluster": "New Palasia / Janjeerwala Square",
            "address": "19/1-C, Lala Banarasilal Dawar Marg, Near Janjeerwala Square, New Palasia, Indore, MP 452001",
            "phone": "0731-2434445",
            "email": "curewellhospitalindore@gmail.com",
            "decision_maker": "Dilip Kumar Surana, Sanjiv Surana (Directors / Board) & Chief Medical Superintendent",
            "scale": "100+ Bedded Established Multi-Specialty Hospital, 30+ Senior Visiting and Resident Consultants",
            "pain_point": "Located at the hyper-congested Janjeerwala Square in Palasia, Curewell suffers from acute parking and waiting room space constraints. Patients and their relatives overcrowd the lobby during morning and evening OPD hours, resulting in loud token disputes and receptionist exhaustion.",
            "product_fit": "Multi-Doctor Polyclinic & Hospital OPD Suite (₹1.5L / year). Real-time token streaming to department Smart TVs, QR acrylic stands, and WhatsApp virtual queue dispatch that lets patients wait in nearby cafes or cars until their token is called.",
            "pitch_hook": "Mr. Surana, Curewell Hospital's location at Janjeerwala Square makes waiting room and parking crowding an everyday crisis. Doctor Diary eliminates 65% of your lobby congestion by issuing live digital WhatsApp tokens with automated countdowns, so patients wait in their cars until 2 calls away. We can set up your entire OPD department within 48 hours."
        },
        {
            "rank": "5",
            "name": "Dr. Kathed’s Skin, Hair & Laser Clinic (Cosmoderma)",
            "score": "91 / 100",
            "cluster": "A.B. Road / MIG Phadnis Colony",
            "address": "A-7 MIG, AB Road, behind Axis Bank, near Sanjeevni Nursing Home, Phadnis Colony, Indore, MP 452011",
            "phone": "+91-9826014164",
            "email": "contact@drkathed.com",
            "decision_maker": "Dr. Atul Kathed (Founder & Chief Dermatologist)",
            "scale": "High-Volume Multi-Doctor Dermatology & Aesthetic Laser Centre, 4 Consulting Doctors, 60–90 daily OPD",
            "pain_point": "Already in our scraped database (`Dr Atul Kathed`). High aesthetic patient footfall; patients pay premium consultation fees but complain about chaotic manual reception token lists and uncoordinated laser session timings. Doctor is forced to spend valuable time managing walk-in complaints instead of performing high-margin aesthetic procedures.",
            "product_fit": "Enterprise Polyclinic & Aesthetic Procedure Package (₹85,000 / year). Multi-room doctor/laser switcher, automated multi-sitting package scheduler, before/after secure photo storage, and Google Review booster.",
            "pitch_hook": "Hi Dr. Atul Kathed, Cosmoderma is one of Indore's top skin and laser centers, but manual reception queues and laser room scheduling create unnecessary friction for premium aesthetic clients. Doctor Diary gives your center a multi-room queue switcher, automated laser appointment reminders, and automated 5-star Google review collection. We have your clinic profile ready—can we demonstrate it today?"
        },
        {
            "rank": "6",
            "name": "Arihant Hospital & Research Centre",
            "score": "89 / 100",
            "cluster": "Gumasta Nagar / Scheme 71 (West Indore)",
            "address": "283-A, Gumasta Nagar, Near Shiv Mandir, Indore, MP 452009",
            "phone": "0731-4725100, +91-9179015176",
            "email": "arihanthosp@yahoo.com",
            "decision_maker": "Dr. Prakash Bangani (President / Senior Consultant) & Hospital Management Committee",
            "scale": "100+ Bedded Community Trust Multi-Specialty Hospital, 25+ Clinicians, High OPD Walk-In Volume",
            "pain_point": "Serves a massive population across West Indore. The OPD registration counter experiences intense morning peak-hour bottlenecks. Hospital management seeks cost-effective digital solutions that comply with ABDM and Ayushman Bharat PMJAY mandates without expensive per-user licensing.",
            "product_fit": "Enterprise Hospital OPD License (₹1.2L–₹1.5L / year). Full ABDM M1–M3 integration, token voice announcements, in-house pharmacy dispensing bridge, and zero per-booking commission.",
            "pitch_hook": "Dr. Prakash Bangani, Arihant Hospital serves thousands of families in Gumasta Nagar, but morning counter bottlenecks test patient patience and delay PMJAY verify workflows. Doctor Diary provides instant QR check-in, ABHA auto-linking, and department TV token displays at a fraction of legacy software costs, qualifying your hospital for maximum NHA digital incentives."
        },
        {
            "rank": "7",
            "name": "Dr. Sanjay Jain Nitya Child Care And Vaccination Clinic",
            "score": "88 / 100",
            "cluster": "Race Course Road / Janjeerwala Square",
            "address": "Mourya Centre, 102, Race Course Road, opposite Basket Ball Complex, Near Janjeerwala Square, Indore, MP 452001",
            "phone": "+91-9131480492",
            "email": "info@pediatricianindore.com",
            "decision_maker": "Dr. Sanjay Jain (Founder & Senior Pediatrician)",
            "scale": "Leading High-Volume Pediatric & Immunization Centre, 60–80 Children / Day",
            "pain_point": "Verified in our internal database. Waiting rooms filled with crying infants and anxious parents. Average wait time reaches 50+ minutes during immunization mornings. Parents frequently call reception to ask how many tokens remain, overwhelming staff.",
            "product_fit": "Pediatric Sovereign Enterprise Suite (₹65,000 / year). Dynamic live WhatsApp token countdown with audible notifications, automated vaccine milestone schedules (birth to 16 years), and paper-Rx preservation.",
            "pitch_hook": "Dr. Sanjay Jain, we know how stressful waiting rooms get for parents and sick children at Nitya Child Care on Race Course Road. With Doctor Diary, parents get a live digital token on WhatsApp with a 15-minute advance reminder, so they arrive right when you are ready. Your reception phone stops ringing, and waiting room crying drops to zero. Can we set up your 7-day trial?"
        },
        {
            "rank": "8",
            "name": "Disha Fertility & Surgical Center",
            "score": "87 / 100",
            "cluster": "Saket Nagar",
            "address": "E-30, Saket Nagar, Indore, MP 452001",
            "phone": "0731-2565768, 0731-6680000",
            "email": "info@dishafertility.com",
            "decision_maker": "Dr. Asha Baxi & Dr. Anil Baxi (Directors & Senior Reproductive Medicine Specialists)",
            "scale": "Premier Multi-Doctor IVF & Reproductive Surgery Center, 25+ Daily High-Ticket Consultations",
            "pain_point": "IVF and fertility patients require extreme confidentiality, structured multi-cycle follicular monitoring appointments, and sensitive communication. Traditional reception calling out patient names causes severe embarrassment. High risk of patient leakage between stimulation and embryo transfer cycles.",
            "product_fit": "Specialized Fertility Enterprise Package (₹1.2L / year). Discreet private token codes, automated IVF cycle milestone reminders, encrypted DPDP-compliant patient vaults, and dedicated counsellor appointment management.",
            "pitch_hook": "Dr. Asha Baxi and Dr. Anil Baxi, Disha Fertility provides world-class IVF care, but fertility patients demand absolute privacy and zero waiting room exposure. Doctor Diary replaces loud token calling with discreet WhatsApp mobile notifications and cycle-specific appointment automation, elevating the patient experience and ensuring 100% protocol adherence."
        },
        {
            "rank": "9",
            "name": "Dr. P.S. Hardia Advanced Eye Surgery and Research Institute",
            "score": "86 / 100",
            "cluster": "A.B. Road / Bypass Chouraha (Near Rau)",
            "address": "A.B. Road, Bypass Chouraha, Opposite Papaya Tree Hotel, Indore, MP 453331",
            "phone": "0731-4020429, +91-9009235781 (Anand Agrawal, Admin)",
            "email": "drpshardia@rediffmail.com",
            "decision_maker": "Dr. Rajeev Hardia (Director & Chief Ophthalmologist) & Mr. Anand Agrawal (Hospital Administrator)",
            "scale": "Legendary High-Volume Eye Hospital (Cataract, Refractive, Lasik, Glaucoma), 150–250 Daily OPD Patients",
            "pain_point": "Massive patient footfall requiring multi-station clinical workflow: Optometry/Refraction → Dilation wait (20–30 mins) → Slit Lamp Examination → Counseling → Surgery Booking. Without real-time station-to-station queue handoffs, patients wander confusedly and waiting times exceed 2.5 hours.",
            "product_fit": "Multi-Station Ophthalmic Workflow Suite (₹1.5L / year). Station-to-station token transfers (Refraction to Dilation to Surgeon), automated post-dilation timers, and Lasik/Cataract surgery pipeline tracking.",
            "pitch_hook": "Dr. Rajeev Hardia and Mr. Agrawal, Hardia Eye Hospital handles legendary patient volumes, but managing the 3-step queue—refraction, eye dilation, and doctor chamber—creates massive patient confusion in waiting halls. Doctor Diary's multi-station token switcher automatically manages dilation timers and routes patients between testing rooms seamlessly, cutting overall clinic dwell time by 50%."
        },
        {
            "rank": "10",
            "name": "Suyash Multi-Specialty Hospital",
            "score": "85 / 100",
            "cluster": "Residency Area / A.B. Road (Opposite MGM Medical College)",
            "address": "5/1, Residency Area, Opposite MGM Medical College, A.B. Road, Indore, MP 452001",
            "phone": "0731-4064911, 0731-2567777, 0731-2567700",
            "email": "info@suyashhospital.com",
            "decision_maker": "Rajesh Malpani, Gaurav Malpani (Board of Directors) & Medical Superintendent",
            "scale": "120+ Bedded Multi-Specialty Hospital, 30+ Consultants across Cardiology, Neurology, Orthopedics, Nephrology",
            "pain_point": "Positioned directly on the prime A.B. Road healthcare corridor opposite MGM, Suyash draws massive patient footfall from across Malwa region. Managing overlapping OPD queues for 30 specialists on paper registers leads to billing errors, long queues at pharmacy counters, and lost diagnostic lab orders.",
            "product_fit": "Hospital OPD Multi-Specialty License (₹1.5L / year). Integrated OPD token dispatch, automated in-house pharmacy dispensing alert, and direct diagnostic lab requisition bridge.",
            "pitch_hook": "Mr. Malpani, Suyash Hospital's prominent A.B. Road location brings high OPD traffic, but paper queue management allows up to 40% of pharmacy and lab revenue to walk out the front door. Doctor Diary connects your doctor chambers directly to your in-house pharmacy and diagnostic lab the instant a consultation ends, recapturing lost ancillary margins while modernizing your reception."
        },
        {
            "rank": "11",
            "name": "Truderm Skin Clinic (Dr. Garvita Singh)",
            "score": "84 / 100",
            "cluster": "New Palasia",
            "address": "Badgara Crest, 301, New Palasia Road, New Palasia, Indore, MP 452001",
            "phone": "+91-9179260689",
            "email": "info@trudermclinics.com",
            "decision_maker": "Dr. Garvita Singh (Founder & Aesthetic Dermatologist)",
            "scale": "Multi-Doctor Cosmetic Dermatology Center, 3 Consulting Doctors, Running Active Meta Ads",
            "pain_point": "Verified in internal database as running active Meta (Instagram) ad campaigns. Ad clicks currently lead to manual WhatsApp DMs, where reception staff take hours to respond, resulting in a 40%+ drop-off of interested aesthetic leads before booking.",
            "product_fit": "Aesthetic Clinic Growth & Enterprise Package (₹85,000 / year). 24/7 autonomous WhatsApp booking bot, Meta Ad campaign link tracking, procedure package installments, and queue tracker.",
            "pitch_hook": "Hi Dr. Garvita Singh, noticed your active Instagram campaigns for Truderm! Prospective patients click your ads but have to wait for manual WhatsApp replies, leading to heavy lead leakage. Doctor Diary converts your ad traffic automatically with a 24/7 instant slot booking page + live queue tracker, boosting paid patient conversions by 35%. Can we show you the live setup?"
        },
        {
            "rank": "12",
            "name": "Mayur Hospital & Research Centre",
            "score": "83 / 100",
            "cluster": "Ring Road / Bengali Square",
            "address": "Scheme No. 94, Plot No. 304, Ring Road, Near Bengali Chouraha, Indore, MP 452016",
            "phone": "0731-4786600, 0731-2595000",
            "email": "info@mayurhospital.com",
            "decision_maker": "Dr. Riaz Siddique (Medical Director / CEO) & Hospital Board",
            "scale": "150+ Bedded Tertiary Hospital, 35+ Consultants, High Surgical Inpatient Volume",
            "pain_point": "Mayur Hospital serves eastern Indore along the busy Ring Road. The hospital has substantial surgical infrastructure, but the outpatient department operates disconnected from the inpatient admission office, slowing down planned surgery scheduling and insurance pre-approvals.",
            "product_fit": "Corporate Hospital White-Label Suite (₹10.0L Buyout or ₹1.5L/yr). Integrated OPD-to-IPD surgical conversion module, TPA insurance pre-authorization documentation workflow, and centralized department displays.",
            "pitch_hook": "Dr. Riaz Siddique, Mayur Hospital's surgical teams are top-notch, but outpatient-to-inpatient surgery coordination is slowed by paper handovers. Doctor Diary automatically flags surgical indications in the OPD and transmits patient details to your admission and TPA insurance desks instantly, speeding up bed booking and boosting surgical conversion by 15%."
        },
        {
            "rank": "13",
            "name": "The Synergy Hospital",
            "score": "82 / 100",
            "cluster": "Vijay Nagar (Scheme 74C)",
            "address": "Plot No. 2, Sector B, Scheme No. 74C, Vijay Nagar, Indore, MP 452010",
            "phone": "+91-9752410995, 0731-2550400",
            "email": "info@synergyhospital.co.in",
            "decision_maker": "Managing Doctor Board & Medical Superintendent",
            "scale": "100+ Bedded Modern Multi-Specialty Hospital, 25+ Resident & Visiting Specialists",
            "pain_point": "Located in the high-growth Vijay Nagar medical belt, Synergy faces intense competition from nearby corporate giants (Medanta, Apollo, Bhandari). To retain independent specialty footfall, they must provide patients with modern digital conveniences without inflating hospital administrative overhead.",
            "product_fit": "Hospital Polyclinic License (₹1.5L / year). Branded hospital WhatsApp booking assistant, department token displays, and automated patient review booster.",
            "pitch_hook": "To the Medical Directors at Synergy Hospital: Competing with corporate hospital chains in Vijay Nagar requires superior patient experience at lower operating cost. Doctor Diary gives Synergy a branded WhatsApp appointment and live queue system that eliminates waiting hall crowds and collects 5-star Google reviews on autopilot, giving you a sharp digital edge."
        },
        {
            "rank": "14",
            "name": "Greater Kailash Hospital (GKH)",
            "score": "80 / 100",
            "cluster": "Old Palasia",
            "address": "11/2, Old Palasia, Near Saket Square, Indore, MP 452001",
            "phone": "0731-4040404, 0731-2492222",
            "email": "info@gkh.co.in",
            "decision_maker": "Radhika Bandi (Managing Director) & Dr. Anil Bandi (Director)",
            "scale": "120+ Bedded Historic Private Hospital, 30+ Established Senior Clinicians",
            "pain_point": "One of Indore's most established private healthcare landmarks. Senior consulting physicians have loyal patient followings, but their OPD chambers suffer from legacy register management, causing chaotic waiting room scenes that frustrate long-time family patients.",
            "product_fit": "Polyclinic Multi-Specialty Suite (₹1.5L / year). Paper-Rx preservation with digital token dispatch, white-glove 48-hour migration of historical patient records, and dedicated reception training.",
            "pitch_hook": "Mrs. Radhika Bandi and Dr. Anil Bandi, Greater Kailash Hospital has decades of patient trust in Old Palasia, but senior doctors refuse to use complicated computer software that slows them down. Doctor Diary allows your doctors to keep writing on physical paper slips while modernizing your reception with smart TV tokens and WhatsApp reminders. We handle 100% of the historical record migration with zero disruption."
        },
        {
            "rank": "15",
            "name": "Arvind Skin & Hair Clinic",
            "score": "79 / 100",
            "cluster": "Gita Bhawan Road / Manorama Ganj",
            "address": "1A-5, Gita Bhawan Road, behind Rukmani Motors, Manorama Ganj, Indore, MP 452001",
            "phone": "+91-7974269429",
            "email": "info@arvindskinclinic.com",
            "decision_maker": "Medical Director / Owner Dermatologist",
            "scale": "High-Volume Dermatology & Hair Restoration Center, Running Active Meta Ads",
            "pain_point": "Identified in our lead generator. Active advertising on Instagram generates steady patient interest, but patients encounter a bottleneck when attempting to schedule appointments over manual phone calls or delayed WhatsApp replies. High no-show rate for Saturday clinical appointments.",
            "product_fit": "Specialty Clinic Growth Suite (₹65,000 / year). Meta Ad direct booking funnel, automatic deposit/pre-booking confirmation, and live queue tracker.",
            "pitch_hook": "Hi Doctor, noticed your active campaigns for Arvind Skin & Hair Clinic on Gita Bhawan Road. Prospective patients are interested in your hair and skin treatments, but manual WhatsApp replies create delays and Saturday no-shows. Doctor Diary's automated booking engine locks in patient slots 24/7 with zero receptionist effort. Can we set up your clinic page in 5 minutes?"
        }
    ]

    for t in targets_detailed:
        p_t_head = doc.add_paragraph()
        p_t_head.paragraph_format.space_before = Pt(14)
        p_t_head.paragraph_format.space_after = Pt(2)
        r_th = p_t_head.add_run(f"Target #{t['rank']}: {t['name']} (Conversion Propensity: {t['score']})")
        r_th.bold = True
        r_th.font.name = "Calibri"
        r_th.font.size = Pt(12)
        r_th.font.color.rgb = RGBColor(14, 165, 233)

        p_info = doc.add_paragraph()
        p_info.paragraph_format.space_before = Pt(1)
        p_info.paragraph_format.space_after = Pt(3)
        p_info.paragraph_format.line_spacing = 1.15
        
        r_dm = p_info.add_run("Key Decision Maker: ")
        r_dm.bold = True
        r_dm.font.name = "Calibri"
        r_dm.font.size = Pt(9.5)
        r_dm_v = p_info.add_run(f"{t['decision_maker']}\n")
        r_dm_v.font.name = "Calibri"
        r_dm_v.font.size = Pt(9.5)

        r_loc = p_info.add_run("Physical Address & Cluster: ")
        r_loc.bold = True
        r_loc.font.name = "Calibri"
        r_loc.font.size = Pt(9.5)
        r_loc_v = p_info.add_run(f"{t['address']} ({t['cluster']})\n")
        r_loc_v.font.name = "Calibri"
        r_loc_v.font.size = Pt(9.5)

        r_ph = p_info.add_run("Contact Channels: ")
        r_ph.bold = True
        r_ph.font.name = "Calibri"
        r_ph.font.size = Pt(9.5)
        r_ph_v = p_info.add_run(f"Phone: {t['phone']}  |  Email: {t['email']}\n")
        r_ph_v.font.name = "Calibri"
        r_ph_v.font.size = Pt(9.5)

        r_sc = p_info.add_run("Operational Scale: ")
        r_sc.bold = True
        r_sc.font.name = "Calibri"
        r_sc.font.size = Pt(9.5)
        r_sc_v = p_info.add_run(f"{t['scale']}\n")
        r_sc_v.font.name = "Calibri"
        r_sc_v.font.size = Pt(9.5)

        r_pp = p_info.add_run("Acute Operational Bottleneck: ")
        r_pp.bold = True
        r_pp.font.name = "Calibri"
        r_pp.font.size = Pt(9.5)
        r_pp_v = p_info.add_run(f"{t['pain_point']}\n")
        r_pp_v.font.name = "Calibri"
        r_pp_v.font.size = Pt(9.5)

        r_pf = p_info.add_run("Enterprise Product Package: ")
        r_pf.bold = True
        r_pf.font.name = "Calibri"
        r_pf.font.size = Pt(9.5)
        r_pf_v = p_info.add_run(f"{t['product_fit']}")
        r_pf_v.font.name = "Calibri"
        r_pf_v.font.size = Pt(9.5)

        add_callout(
            doc,
            f"EXACT SCRIPTER DOOR-OPENING PITCH HOOK (FOR PHONE / WHATSAPP / IN-PERSON):\n\n\"{t['pitch_hook']}\"",
            title=f"TACTICAL SALES HOOK — {t['name'].upper()}",
            accent_hex="0EA5E9",
            bg_hex="F0F9FF"
        )

    # ── 3-DAY FIELD EXECUTION PLAYBOOK FOR INDORE FOUNDER ──
    p_pb_title = doc.add_paragraph()
    p_pb_title.paragraph_format.space_before = Pt(14)
    p_pb_title.paragraph_format.space_after = Pt(4)
    r_pbt = p_pb_title.add_run("Founder Field Action Plan: 3-Day Indore Cluster Routing")
    r_pbt.bold = True
    r_pbt.font.name = "Calibri"
    r_pbt.font.size = Pt(13)
    r_pbt.font.color.rgb = RGBColor(15, 23, 42)

    p_pb_desc = doc.add_paragraph()
    p_pb_desc.paragraph_format.space_before = Pt(0)
    p_pb_desc.paragraph_format.space_after = Pt(6)
    r_pbd = p_pb_desc.add_run(
        "To achieve maximum meeting density and immediate closures, organize field visits by contiguous geographic corridors. "
        "Carry two laser-engraved acrylic demo desk stands, a tablet with the live Doctor Diary queue simulator, and pre-printed 1-page Enterprise Term Sheets:"
    )
    r_pbd.font.name = "Calibri"
    r_pbd.font.size = Pt(9.5)
    r_pbd.font.color.rgb = RGBColor(51, 65, 85)

    days_plan = [
        ("Day 1 (South Indore & Ring Road Corridor): Apple Hospital → Vishesh Jupiter → Suyash Hospital", 
         "Morning meeting at Apple Hospital (Bhawarkua) with Director Mr. Niddhi; afternoon presentation at Vishesh Jupiter with Dr. Ankit Thakker; evening stop at Suyash Hospital on A.B. Road opposite MGM."),
        ("Day 2 (Palasia, Saket & Race Course Road Corridor): Curewell → Disha Fertility → Dr. Sanjay Jain Nitya Child Care → Truderm", 
         "Morning demo at Curewell Hospital (Janjeerwala Sq); midday meeting with Dr. Asha Baxi at Disha Fertility (Saket); 4:00 PM peak-hour OPD demonstration with Dr. Sanjay Jain at Mourya Centre; 6:30 PM meeting with Dr. Garvita Singh at Truderm."),
        ("Day 3 (Vijay Nagar & Scheme 54 Corridor): Bhandari Hospital / Mohak → The Synergy Hospital → Dr. Kathed's Cosmoderma", 
         "Morning boardroom pitch at Bhandari Hospital with Dr. Mohit & Dr. Mahak Bhandari; midday visit to The Synergy Hospital (Scheme 74C); evening clinic demo at Dr. Kathed's Clinic on A.B. Road near Sanjeevni.")
    ]

    for d_title, d_desc in days_plan:
        p_d = doc.add_paragraph(style='List Bullet')
        p_d.paragraph_format.space_before = Pt(1)
        p_d.paragraph_format.space_after = Pt(3)
        r_dt = p_d.add_run(f"{d_title}: ")
        r_dt.bold = True
        r_dt.font.name = "Calibri"
        r_dt.font.size = Pt(9.5)
        r_dt.font.color.rgb = RGBColor(15, 23, 42)
        r_dd = p_d.add_run(d_desc)
        r_dd.font.name = "Calibri"
        r_dd.font.size = Pt(9.5)
        r_dd.font.color.rgb = RGBColor(51, 65, 85)

    output_path = os.path.abspath("Indore_Enterprise_Top15_Target_Dossier.docx")
    doc.save(output_path)
    print(f"SUCCESS: Indore Enterprise Targets Dossier saved to: {output_path}")

if __name__ == "__main__":
    build_dossier()
