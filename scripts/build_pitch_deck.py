import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_deck(output_path="Pratwi_Solutions_Pitch_Deck_Master.pptx"):
    prs = pptx.Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Premium Venture Studio Color Palette
    BG_COLOR = RGBColor(9, 14, 26)           # #090E1A Deep Midnight Slate
    CARD_BG = RGBColor(15, 23, 42)           # #0F172A Slate 900
    CARD_BG_ALT = RGBColor(19, 30, 49)       # #131E31 Slate 850
    CARD_BORDER = RGBColor(30, 41, 59)       # #1E293B Slate 800
    CARD_BORDER_ACCENT = RGBColor(14, 165, 233) # #0EA5E9 Sky Cyan
    TEXT_WHITE = RGBColor(255, 255, 255)     # #FFFFFF Pure White
    TEXT_SILVER = RGBColor(226, 232, 240)    # #E2E8F0 Crisp Silver
    TEXT_MUTED = RGBColor(148, 163, 184)     # #94A3B8 Slate Gray
    ACCENT_CYAN = RGBColor(14, 165, 233)     # #0EA5E9 Sky Blue
    ACCENT_GREEN = RGBColor(16, 185, 129)    # #10B981 Emerald
    ACCENT_AMBER = RGBColor(245, 158, 11)    # #F59E0B Warm Amber
    BADGE_BG_CYAN = RGBColor(12, 38, 64)     # Cyan tint
    BADGE_BG_GREEN = RGBColor(12, 48, 38)    # Green tint
    BADGE_BG_AMBER = RGBColor(56, 38, 12)    # Amber tint

    FONT_MAIN = "Segoe UI"
    FONT_TITLE = "Segoe UI"

    def set_slide_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_COLOR
        bg.line.fill.background()
        return bg

    def add_header(slide, badge_text, title_text, subtitle_text, slide_num=None):
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.48), Inches(3.2), Inches(0.32))
        badge.fill.solid()
        badge.fill.fore_color.rgb = BADGE_BG_CYAN
        badge.line.color.rgb = ACCENT_CYAN
        badge.line.width = Pt(1)
        tf_b = badge.text_frame
        tf_b.word_wrap = False
        tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf_b.margin_left = tf_b.margin_right = tf_b.margin_top = tf_b.margin_bottom = 0
        p_b = tf_b.paragraphs[0]
        p_b.text = badge_text.upper()
        p_b.alignment = PP_ALIGN.CENTER
        p_b.font.name = FONT_MAIN
        p_b.font.size = Pt(9.5)
        p_b.font.bold = True
        p_b.font.color.rgb = ACCENT_CYAN

        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.85), Inches(11.733), Inches(1.15))
        tf = header_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

        p_title = tf.paragraphs[0]
        p_title.text = title_text
        p_title.font.name = FONT_TITLE
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_WHITE
        p_title.space_after = Pt(4)

        p_sub = tf.add_paragraph()
        p_sub.text = subtitle_text
        p_sub.font.name = FONT_MAIN
        p_sub.font.size = Pt(12)
        p_sub.font.color.rgb = TEXT_MUTED

        footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.1), Inches(11.733), Inches(0.3))
        tf_f = footer_box.text_frame
        tf_f.margin_left = tf_f.margin_right = tf_f.margin_top = tf_f.margin_bottom = 0
        p_f = tf_f.paragraphs[0]
        num_str = f" · SLIDE {slide_num:02d}" if slide_num else ""
        p_f.text = f"NATUREXPRESS  |  VENTURE STUDIO BY PRATWI SOLUTIONS PVT. LTD.  |  CONFIDENTIAL{num_str}"
        p_f.font.name = FONT_MAIN
        p_f.font.size = Pt(8.5)
        p_f.font.color.rgb = RGBColor(90, 105, 125)

    def add_card(slide, left, top, width, height, border_color=CARD_BORDER, fill_color=CARD_BG):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = fill_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
        return card

    # =========================================================================
    # SLIDE 1: THE OPENING (NatureXpress Venture Studio)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    left_card = add_card(s1, Inches(0.8), Inches(0.8), Inches(6.5), Inches(5.9), CARD_BORDER_ACCENT, CARD_BG)

    tb1 = s1.shapes.add_textbox(Inches(1.2), Inches(1.15), Inches(5.7), Inches(5.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_right = tf1.margin_top = tf1.margin_bottom = 0

    p1 = tf1.paragraphs[0]
    p1.text = "VENTURE STUDIO  ·  PRATWI SOLUTIONS PRIVATE LIMITED"
    p1.font.name = FONT_MAIN
    p1.font.size = Pt(10)
    p1.font.bold = True
    p1.font.color.rgb = ACCENT_CYAN
    p1.space_after = Pt(14)

    p2 = tf1.add_paragraph()
    p2.text = "NATUREXPRESS"
    p2.font.name = FONT_TITLE
    p2.font.size = Pt(40)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_WHITE
    p2.space_after = Pt(8)

    p3 = tf1.add_paragraph()
    p3.text = "Building the Operating Layer Businesses Are Missing."
    p3.font.name = FONT_MAIN
    p3.font.size = Pt(18)
    p3.font.bold = True
    p3.font.color.rgb = ACCENT_GREEN
    p3.space_after = Pt(14)

    p4 = tf1.add_paragraph()
    p4.text = (
        "We identify deep workflow friction in traditional non-metro industries, build focused "
        "vertical software products, validate with frontline operators, and develop ventures around them."
    )
    p4.font.name = FONT_MAIN
    p4.font.size = Pt(12)
    p4.font.color.rgb = TEXT_SILVER
    p4.space_after = Pt(18)

    p5 = tf1.add_paragraph()
    p5.text = "FIVE SPECIALIZED INDUSTRY VENTURES:"
    p5.font.name = FONT_MAIN
    p5.font.size = Pt(9.5)
    p5.font.bold = True
    p5.font.color.rgb = TEXT_MUTED
    p5.space_after = Pt(6)

    p6 = tf1.add_paragraph()
    p6.text = "Healthcare  ·  CA Firms  ·  Automotive  ·  Compliance  ·  Agriculture"
    p6.font.name = FONT_MAIN
    p6.font.size = Pt(12)
    p6.font.bold = True
    p6.font.color.rgb = TEXT_WHITE
    p6.space_after = Pt(22)

    p7 = tf1.add_paragraph()
    p7.text = "STUDIO PORTAL: naturexpress.in"
    p7.font.name = FONT_MAIN
    p7.font.size = Pt(11)
    p7.font.bold = True
    p7.font.color.rgb = ACCENT_CYAN

    # Right Showcase Image: Studio Core Architecture
    right_card = add_card(s1, Inches(7.5), Inches(0.8), Inches(5.033), Inches(5.9))
    studio_hero_img = "deck_assets/crops/studio_hero_card.png"
    if os.path.exists(studio_hero_img):
        s1.shapes.add_picture(studio_hero_img, Inches(7.65), Inches(0.95), width=Inches(4.733))

    tb_img_cap = s1.shapes.add_textbox(Inches(7.65), Inches(4.35), Inches(4.733), Inches(2.1))
    tf_cap = tb_img_cap.text_frame
    tf_cap.word_wrap = True
    p_cap1 = tf_cap.paragraphs[0]
    p_cap1.text = "THE STUDIO THESIS"
    p_cap1.font.name = FONT_MAIN
    p_cap1.font.size = Pt(10)
    p_cap1.font.bold = True
    p_cap1.font.color.rgb = ACCENT_CYAN
    p_cap1.space_after = Pt(4)

    p_cap2 = tf_cap.add_paragraph()
    p_cap2.text = (
        "NatureXpress is not asking investors to believe in five separate, unrelated ideas. "
        "We are a disciplined venture studio that has already built working software assets "
        "across real-economy industries where existing workflows are broken and manual."
    )
    p_cap2.font.name = FONT_MAIN
    p_cap2.font.size = Pt(10.5)
    p_cap2.font.color.rgb = TEXT_SILVER

    # =========================================================================
    # SLIDE 2: THE PROBLEM WE SEE DIFFERENTLY
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(
        s2,
        badge_text="The Market Reality",
        title_text="Industries Don't Need Another Platform. They Need the Missing Operating Layer.",
        subtitle_text="Real-economy enterprises already have customers and staff—but their daily coordination runs on paper, calls, and WhatsApp.",
        slide_num=2
    )

    cards_data = [
        {
            "tag": "HEALTHCARE CLINICS",
            "friction": "The clinic has doctors, staff, and patients—but patient acquisition, waiting queues, prescriptions, and follow-ups remain fragmented across paper registers.",
            "missing": "The Missing Layer: Front-desk queue OS + automated WhatsApp patient retention.",
            "color": ACCENT_CYAN
        },
        {
            "tag": "CA & TAX PRACTICES",
            "friction": "Client documents, tax notices, audit requests, and statutory deadlines move across cluttered WhatsApp groups, emails, and lost desktop folders.",
            "missing": "The Missing Layer: Client-facing document vault + unified CA audit workspace.",
            "color": ACCENT_GREEN
        },
        {
            "tag": "AUTOMOTIVE GARAGES",
            "friction": "Multi-bay service centers track vehicle updates, technician tasks, parts inventory, and customer quotes on physical notepads, causing parts theft and disputes.",
            "missing": "The Missing Layer: Vehicle-centric job card & live bay telemetry.",
            "color": ACCENT_AMBER
        },
        {
            "tag": "COMPLIANCE & AGRI",
            "friction": "Exporters face strict EUDR deforestation bans without digital provenance; farm-level data remains completely stranded without verifiable geo-polygons.",
            "missing": "The Missing Layer: Traceable polygon audit & digital export compliance dossier.",
            "color": ACCENT_CYAN
        }
    ]

    card_w = Inches(2.78)
    card_gap = Inches(0.2)
    card_top = Inches(2.15)
    card_h = Inches(3.5)

    for i, c in enumerate(cards_data):
        c_left = Inches(0.8) + i * (card_w + card_gap)
        add_card(s2, c_left, card_top, card_w, card_h)

        tb = s2.shapes.add_textbox(c_left + Inches(0.2), card_top + Inches(0.25), card_w - Inches(0.4), card_h - Inches(0.5))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = c["tag"]
        p1.font.name = FONT_MAIN
        p1.font.size = Pt(11)
        p1.font.bold = True
        p1.font.color.rgb = c["color"]
        p1.space_after = Pt(10)

        p2 = tf.add_paragraph()
        p2.text = "THE BROKEN WORKFLOW:"
        p2.font.name = FONT_MAIN
        p2.font.size = Pt(9)
        p2.font.bold = True
        p2.font.color.rgb = TEXT_MUTED
        p2.space_after = Pt(4)

        p3 = tf.add_paragraph()
        p3.text = c["friction"]
        p3.font.name = FONT_MAIN
        p3.font.size = Pt(10)
        p3.font.color.rgb = TEXT_SILVER
        p3.space_after = Pt(14)

        p4 = tf.add_paragraph()
        p4.text = c["missing"]
        p4.font.name = FONT_MAIN
        p4.font.size = Pt(10.5)
        p4.font.bold = True
        p4.font.color.rgb = TEXT_WHITE

    banner = add_card(s2, Inches(0.8), Inches(5.85), Inches(11.733), Inches(1.0), CARD_BORDER_ACCENT, CARD_BG_ALT)
    tb_b = s2.shapes.add_textbox(Inches(1.1), Inches(5.92), Inches(11.133), Inches(0.85))
    tf_b = tb_b.text_frame
    tf_b.word_wrap = True
    p_b1 = tf_b.paragraphs[0]
    p_b1.text = "WHY GENERIC SAAS FAILS THESE BUSINESSES:"
    p_b1.font.name = FONT_MAIN
    p_b1.font.size = Pt(9.5)
    p_b1.font.bold = True
    p_b1.font.color.rgb = ACCENT_CYAN
    p_b1.space_after = Pt(3)

    p_b2 = tf_b.add_paragraph()
    p_b2.text = "Generic US and metro SaaS targets desk workers on laptops. NatureXpress builds for frontline operators—doctors, garage managers, CAs, and agri-exporters—who demand zero learning curve, instant WhatsApp workflows, and turnkey setup."
    p_b2.font.name = FONT_MAIN
    p_b2.font.size = Pt(10)
    p_b2.font.color.rgb = TEXT_SILVER

    # =========================================================================
    # SLIDE 3: WHY A VENTURE STUDIO?
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(
        s3,
        badge_text="Operating Model",
        title_text="One Shared Kernel. Multiple High-Margin Vertical Ventures.",
        subtitle_text="A venture studio is not an agency making software to order. It develops reusable software assets and repeatable business models.",
        slide_num=3
    )

    steps = [
        {
            "num": "01",
            "name": "DISCOVER",
            "desc": "Identify painful, recurring workflow bottlenecks in traditional non-metro industries where operators have high willingness to pay.",
            "color": ACCENT_CYAN
        },
        {
            "num": "02",
            "name": "BUILD",
            "desc": "Develop a razor-sharp vertical operating system using our pre-built shared kernel (Auth, WhatsApp APIs, Billing, Cloud DB).",
            "color": ACCENT_GREEN
        },
        {
            "num": "03",
            "name": "VALIDATE",
            "desc": "Deploy directly into live operations (e.g. paying clinics, active CAs) to test daily retention, real usage, and customer economics.",
            "color": ACCENT_AMBER
        },
        {
            "num": "04",
            "name": "GROW / PARTNER",
            "desc": "Establish localized commercial distribution, white-label licenses, or spin out independent joint ventures with industry leaders.",
            "color": ACCENT_CYAN
        }
    ]

    s_w = Inches(2.78)
    s_gap = Inches(0.2)
    s_top = Inches(2.15)
    s_h = Inches(2.65)

    for i, st in enumerate(steps):
        s_left = Inches(0.8) + i * (s_w + s_gap)
        add_card(s3, s_left, s_top, s_w, s_h)

        tb = s3.shapes.add_textbox(s_left + Inches(0.2), s_top + Inches(0.2), s_w - Inches(0.4), s_h - Inches(0.4))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = st["num"]
        p1.font.name = FONT_TITLE
        p1.font.size = Pt(28)
        p1.font.bold = True
        p1.font.color.rgb = st["color"]
        p1.space_after = Pt(2)

        p2 = tf.add_paragraph()
        p2.text = st["name"]
        p2.font.name = FONT_MAIN
        p2.font.size = Pt(13)
        p2.font.bold = True
        p2.font.color.rgb = TEXT_WHITE
        p2.space_after = Pt(8)

        p3 = tf.add_paragraph()
        p3.text = st["desc"]
        p3.font.name = FONT_MAIN
        p3.font.size = Pt(9.8)
        p3.font.color.rgb = TEXT_SILVER

    comp_card = add_card(s3, Inches(0.8), Inches(5.05), Inches(11.733), Inches(1.8), CARD_BORDER, CARD_BG_ALT)

    tb_c = s3.shapes.add_textbox(Inches(1.1), Inches(5.15), Inches(11.133), Inches(1.6))
    tf_c = tb_c.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = tf_c.margin_right = tf_c.margin_top = tf_c.margin_bottom = 0

    p_c_head = tf_c.paragraphs[0]
    p_c_head.text = "THE VENTURE STUDIO ADVANTAGE (MODELED AFTER ATOMIC VC & ZOHO)"
    p_c_head.font.name = FONT_MAIN
    p_c_head.font.size = Pt(10)
    p_c_head.font.bold = True
    p_c_head.font.color.rgb = ACCENT_GREEN
    p_c_head.space_after = Pt(6)

    p_c_body1 = tf_c.add_paragraph()
    p_c_body1.text = "• Traditional Agency: Builds custom software for clients; retains 0% equity, receives one-off fees, zero compounding IP."
    p_c_body1.font.name = FONT_MAIN
    p_c_body1.font.size = Pt(9.5)
    p_c_body1.font.color.rgb = TEXT_SILVER
    p_c_body1.space_after = Pt(4)

    p_c_body2 = tf_c.add_paragraph()
    p_c_body2.text = "• Single-Product Startup: Bets everything on 1 idea; absorbs 100% fixed engineering and cloud overhead; binary survival risk."
    p_c_body2.font.name = FONT_MAIN
    p_c_body2.font.size = Pt(9.5)
    p_c_body2.font.color.rgb = TEXT_SILVER
    p_c_body2.space_after = Pt(4)

    p_c_body3 = tf_c.add_paragraph()
    p_c_body3.text = "• NatureXpress Studio: 1 shared engineering kernel powers multiple high-margin vertical products; cuts 70% redundant engineering; 100% retained IP."
    p_c_body3.font.name = FONT_MAIN
    p_c_body3.font.size = Pt(9.8)
    p_c_body3.font.bold = True
    p_c_body3.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 4: WHAT WE HAVE ACTUALLY BUILT (The Live Portfolio)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(
        s4,
        badge_text="Production-Ready Portfolio",
        title_text="We Build Before We Pitch. Real Interfaces Across Five Industries.",
        subtitle_text="We do not present mockups or empty concepts. NatureXpress has engineered working software with active web endpoints.",
        slide_num=4
    )

    products = [
        {
            "name": "Doctor Diary",
            "stage": "LIVE · PAYING CLIENT",
            "url": "doctor.naturexpress.in",
            "img": "deck_assets/crops/doctor_diary_card.png",
            "desc": "Clinic growth & queue OS. Real-time token dispatch, ABDM-ready EMR, automated WhatsApp patient follow-ups.",
            "color": ACCENT_GREEN
        },
        {
            "name": "CA Practice Suite",
            "stage": "LIVE BETA",
            "url": "ca.naturexpress.in",
            "img": "deck_assets/crops/ca_practice_card.png",
            "desc": "Connected workspace for CA firms. Encrypted document vault, automated GST & tax notice tracking, multi-client portal.",
            "color": ACCENT_CYAN
        },
        {
            "name": "EUDR Compliance",
            "stage": "LIVE BETA",
            "url": "eudr.naturexpress.in",
            "img": "deck_assets/crops/eudr_compliance_card.png",
            "desc": "Traceability platform for export supply chains. Geo-coordinate polygon capture and deforestation audit documentation.",
            "color": ACCENT_CYAN
        },
        {
            "name": "Shyam Automotive",
            "stage": "PROTOTYPE",
            "url": "auto.naturexpress.in",
            "img": "deck_assets/crops/automotive_card.png",
            "desc": "Vehicle-centric workshop OS. Digital job cards, bay status tracking, parts inventory audit, and instant WhatsApp estimates.",
            "color": ACCENT_AMBER
        },
        {
            "name": "Kisan Agri Platform",
            "stage": "LIVE BETA",
            "url": "kisan.naturexpress.in",
            "img": "deck_assets/crops/kisan_agri_card.png",
            "desc": "Digital agriculture workflows. Farm-level crop advisory, sowing cycle tracking, yield logs, and regional mandi prices.",
            "color": ACCENT_CYAN
        }
    ]

    p_w = Inches(2.22)
    p_gap = Inches(0.158)
    p_top = Inches(2.15)
    p_h = Inches(4.7)

    for i, prod in enumerate(products):
        p_left = Inches(0.8) + i * (p_w + p_gap)
        add_card(s4, p_left, p_top, p_w, p_h)

        if os.path.exists(prod["img"]):
            s4.shapes.add_picture(prod["img"], p_left + Inches(0.1), p_top + Inches(0.12), width=p_w - Inches(0.2))

        tb = s4.shapes.add_textbox(p_left + Inches(0.12), p_top + Inches(1.5), p_w - Inches(0.24), Inches(3.05))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

        p_badge = tf.paragraphs[0]
        p_badge.text = prod["stage"]
        p_badge.font.name = FONT_MAIN
        p_badge.font.size = Pt(8.5)
        p_badge.font.bold = True
        p_badge.font.color.rgb = prod["color"]
        p_badge.space_after = Pt(4)

        p_t = tf.add_paragraph()
        p_t.text = prod["name"]
        p_t.font.name = FONT_TITLE
        p_t.font.size = Pt(13)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_WHITE
        p_t.space_after = Pt(2)

        p_u = tf.add_paragraph()
        p_u.text = prod["url"]
        p_u.font.name = FONT_MAIN
        p_u.font.size = Pt(8.5)
        p_u.font.bold = True
        p_u.font.color.rgb = ACCENT_CYAN
        p_u.space_after = Pt(8)

        p_d = tf.add_paragraph()
        p_d.text = prod["desc"]
        p_d.font.name = FONT_MAIN
        p_d.font.size = Pt(9.2)
        p_d.font.color.rgb = TEXT_SILVER

    # =========================================================================
    # SLIDE 5: FIVE INDUSTRIES. ONE BUILDING PHILOSOPHY.
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(
        s5,
        badge_text="System Architecture",
        title_text="We Don't Start With Features. We Anchor to the Unit of Work.",
        subtitle_text="The portfolio doesn't share random features. Each product models the operational atom that the industry revolves around.",
        slide_num=5
    )

    units = [
        {
            "venture": "DOCTOR DIARY",
            "unit": "THE PATIENT VISIT",
            "input": "Patient Books Appointment",
            "flow": "• WhatsApp token issuance\n• Front-desk live queue sync\n• Doctor Rx record in 60s\n• Automated 15-day review SMS",
            "color": ACCENT_GREEN
        },
        {
            "venture": "CA PRACTICE",
            "unit": "THE CLIENT ENGAGEMENT",
            "input": "Financial Year Onboarding",
            "flow": "• Encrypted document requests\n• Direct GST notice ingest\n• Team review assignment\n• Verified filing sign-off",
            "color": ACCENT_CYAN
        },
        {
            "venture": "AUTOMOTIVE",
            "unit": "THE VEHICLE IN-BAY",
            "input": "Car Drives Into Service Bay",
            "flow": "• Digital job-card opening\n• QR parts stock deduction\n• WhatsApp photo estimate\n• Final invoice & gate pass",
            "color": ACCENT_AMBER
        },
        {
            "venture": "EUDR COMPLIANCE",
            "unit": "THE EXPORT BATCH",
            "input": "Consignment Sourcing",
            "flow": "• Farm polygon geo-tagging\n• Deforestation map check\n• Due diligence dossier creation\n• Customs export certification",
            "color": ACCENT_CYAN
        },
        {
            "venture": "KISAN AGRI",
            "unit": "THE FARMER ACRE",
            "input": "Crop Sowing Cycle",
            "flow": "• Soil & climate advisory\n• Seed & fertilizer log\n• Real-time mandi rates\n• Yield & revenue audit",
            "color": ACCENT_GREEN
        }
    ]

    u_w = Inches(2.22)
    u_gap = Inches(0.158)
    u_top = Inches(2.15)
    u_h = Inches(4.7)

    for i, u in enumerate(units):
        u_left = Inches(0.8) + i * (u_w + u_gap)
        add_card(s5, u_left, u_top, u_w, u_h)

        tb = s5.shapes.add_textbox(u_left + Inches(0.15), u_top + Inches(0.2), u_w - Inches(0.3), u_h - Inches(0.4))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = u["venture"]
        p1.font.name = FONT_MAIN
        p1.font.size = Pt(9.5)
        p1.font.bold = True
        p1.font.color.rgb = u["color"]
        p1.space_after = Pt(4)

        p2 = tf.add_paragraph()
        p2.text = u["unit"]
        p2.font.name = FONT_TITLE
        p2.font.size = Pt(13)
        p2.font.bold = True
        p2.font.color.rgb = TEXT_WHITE
        p2.space_after = Pt(14)

        p3 = tf.add_paragraph()
        p3.text = "TRIGGER EVENT:"
        p3.font.name = FONT_MAIN
        p3.font.size = Pt(8.5)
        p3.font.bold = True
        p3.font.color.rgb = TEXT_MUTED
        p3.space_after = Pt(2)

        p4 = tf.add_paragraph()
        p4.text = u["input"]
        p4.font.name = FONT_MAIN
        p4.font.size = Pt(10)
        p4.font.bold = True
        p4.font.color.rgb = TEXT_SILVER
        p4.space_after = Pt(14)

        p5 = tf.add_paragraph()
        p5.text = "OPERATING PIPELINE:"
        p5.font.name = FONT_MAIN
        p5.font.size = Pt(8.5)
        p5.font.bold = True
        p5.font.color.rgb = TEXT_MUTED
        p5.space_after = Pt(4)

        p6 = tf.add_paragraph()
        p6.text = u["flow"]
        p6.font.name = FONT_MAIN
        p6.font.size = Pt(9.5)
        p6.font.color.rgb = TEXT_SILVER

    # =========================================================================
    # SLIDE 6: WHY NATUREXPRESS? (The Studio Moat)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(
        s6,
        badge_text="Strategic Moat",
        title_text="Why NatureXpress? Four Pillars of Studio Advantage.",
        subtitle_text="We avoid generic buzzwords like 'AI-driven' or 'innovative team'. Our advantage is rooted in verifiable execution principles.",
        slide_num=6
    )

    pillars = [
        {
            "num": "01",
            "title": "We Build Before We Pitch",
            "lead": "Working software over empty slides.",
            "desc": "We do not raise capital on slide decks alone. Every venture starts with actual codebase development, live web endpoints, and operational stress-testing.",
            "color": ACCENT_CYAN
        },
        {
            "num": "02",
            "title": "Frontline Workflow Depth",
            "lead": "Designed for real operators, not techies.",
            "desc": "Clinics, CA practices, and workshops have distinct cultural and commercial constraints. We design around zero-training adoption via WhatsApp and simple interfaces.",
            "color": ACCENT_GREEN
        },
        {
            "num": "03",
            "title": "Compounding Technical Kernel",
            "lead": "Build once, deploy across five engines.",
            "desc": "Authentication, cloud databases, WhatsApp delivery engines, and billing microservices are shared studio assets. Every new venture launches 4x faster at 25% of normal cost.",
            "color": ACCENT_AMBER
        },
        {
            "num": "04",
            "title": "Ready for Operating Partners",
            "lead": "Domain experts scale the business.",
            "desc": "We pair proven software with industry operators—clinical associations, dealer networks, and CA groups—who provide instant customer distribution and domain leadership.",
            "color": ACCENT_CYAN
        }
    ]

    pil_w = Inches(5.7)
    pil_h = Inches(2.15)
    coords = [
        (Inches(0.8), Inches(2.15)),
        (Inches(6.8), Inches(2.15)),
        (Inches(0.8), Inches(4.65)),
        (Inches(6.8), Inches(4.65))
    ]

    for p_info, (left, top) in zip(pillars, coords):
        add_card(s6, left, top, pil_w, pil_h)

        tb = s6.shapes.add_textbox(left + Inches(0.25), top + Inches(0.2), pil_w - Inches(0.5), pil_h - Inches(0.4))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = f"{p_info['num']}  ·  {p_info['title']}"
        p1.font.name = FONT_TITLE
        p1.font.size = Pt(14)
        p1.font.bold = True
        p1.font.color.rgb = TEXT_WHITE
        p1.space_after = Pt(2)

        p2 = tf.add_paragraph()
        p2.text = p_info["lead"]
        p2.font.name = FONT_MAIN
        p2.font.size = Pt(10)
        p2.font.bold = True
        p2.font.color.rgb = p_info["color"]
        p2.space_after = Pt(6)

        p3 = tf.add_paragraph()
        p3.text = p_info["desc"]
        p3.font.name = FONT_MAIN
        p3.font.size = Pt(9.5)
        p3.font.color.rgb = TEXT_SILVER

    # =========================================================================
    # SLIDE 7: OUR FIRST PROOF POINT: DOCTOR DIARY (No overlap layout)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(
        s7,
        badge_text="Execution Proof Point",
        title_text="From Architecture to Paying Customer: Doctor Diary's Field Validation.",
        subtitle_text="Early validation is not inflated claims. We crossed the hardest B2B hurdle: getting a traditional clinic to pay for daily operating software.",
        slide_num=7
    )

    left_c = add_card(s7, Inches(0.8), Inches(2.15), Inches(5.4), Inches(4.7))
    tb_l = s7.shapes.add_textbox(Inches(1.1), Inches(2.35), Inches(4.8), Inches(4.3))
    tf_l = tb_l.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = tf_l.margin_right = tf_l.margin_top = tf_l.margin_bottom = 0

    p_l1 = tf_l.paragraphs[0]
    p_l1.text = "HARD VALIDATION METRIC"
    p_l1.font.name = FONT_MAIN
    p_l1.font.size = Pt(10)
    p_l1.font.bold = True
    p_l1.font.color.rgb = ACCENT_GREEN
    p_l1.space_after = Pt(4)

    p_l2 = tf_l.add_paragraph()
    p_l2.text = "1 Active Paying Clinic"
    p_l2.font.name = FONT_TITLE
    p_l2.font.size = Pt(26)
    p_l2.font.bold = True
    p_l2.font.color.rgb = TEXT_WHITE
    p_l2.space_after = Pt(4)

    p_l3 = tf_l.add_paragraph()
    p_l3.text = "Pal Clinic, Pandri, Raipur  ·  Live commercial deployment"
    p_l3.font.name = FONT_MAIN
    p_l3.font.size = Pt(10.5)
    p_l3.font.color.rgb = ACCENT_CYAN
    p_l3.space_after = Pt(16)

    p_l4 = tf_l.add_paragraph()
    p_l4.text = "WHAT THIS HONESTLY PROVES:"
    p_l4.font.name = FONT_MAIN
    p_l4.font.size = Pt(9.5)
    p_l4.font.bold = True
    p_l4.font.color.rgb = TEXT_MUTED
    p_l4.space_after = Pt(6)

    points = [
        "✓ Real Deployment: The product is not a mock; it manages live patient queues every single morning.",
        "✓ Commercial Proof: A clinic owner saw enough daily value to write a cheque rather than rely on free alternatives.",
        "✓ High Stickiness: Zero churn since onboarding; reception staff rely on the live queue and token screens daily.",
        "✓ ABDM Foundation: Built with modular patient record architecture ready for national health compliance."
    ]
    for pt in points:
        p_pt = tf_l.add_paragraph()
        p_pt.text = pt
        p_pt.font.name = FONT_MAIN
        p_pt.font.size = Pt(9.5)
        p_pt.font.color.rgb = TEXT_SILVER
        p_pt.space_after = Pt(6)

    # Right Column: Visual Product Proof (Image resized cleanly with generous gap below)
    right_c = add_card(s7, Inches(6.5), Inches(2.15), Inches(6.033), Inches(4.7))
    dash_img = "deck_assets/crops/doctor_diary_proof_card.png"
    if os.path.exists(dash_img):
        # 4.4 inches width -> 2.93 inches height. Ends at 2.28 + 2.93 = 5.21 inches
        s7.shapes.add_picture(dash_img, Inches(7.316), Inches(2.28), width=Inches(4.4))

    # Next challenge container box (Top 5.35 -> 0.14" gap, ends at 6.65)
    next_card = add_card(s7, Inches(6.75), Inches(5.35), Inches(5.533), Inches(1.3), CARD_BORDER, CARD_BG_ALT)
    tb_r_cap = s7.shapes.add_textbox(Inches(6.95), Inches(5.45), Inches(5.133), Inches(1.1))
    tf_rc = tb_r_cap.text_frame
    tf_rc.word_wrap = True
    tf_rc.margin_left = tf_rc.margin_right = tf_rc.margin_top = tf_rc.margin_bottom = 0
    p_rc1 = tf_rc.paragraphs[0]
    p_rc1.text = "NEXT COMMERCIAL CHALLENGE FOR DOCTOR DIARY:"
    p_rc1.font.name = FONT_MAIN
    p_rc1.font.size = Pt(9.5)
    p_rc1.font.bold = True
    p_rc1.font.color.rgb = ACCENT_AMBER
    p_rc1.space_after = Pt(3)

    p_rc2 = tf_rc.add_paragraph()
    p_rc2.text = "Having validated one paying clinic, the milestone is now proving repeatable acquisition, referral loops, and unit economics across regional polyclinics."
    p_rc2.font.name = FONT_MAIN
    p_rc2.font.size = Pt(9.5)
    p_rc2.font.color.rgb = TEXT_SILVER

    # =========================================================================
    # SLIDE 8: HOW THE VENTURES CAN MAKE MONEY
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(
        s8,
        badge_text="Monetization Architecture",
        title_text="Different Industries. Different Commercial Economics.",
        subtitle_text="We reject one-size-fits-all $15 credit card pricing. Each venture monetization matches how that vertical actually spends money.",
        slide_num=8
    )

    models = [
        {
            "venture": "Doctor Diary",
            "target": "Clinics & Polyclinics",
            "model": "Clinic Subscriptions + Kiosk Hardware",
            "pricing": "₹18,000 – ₹48,000 / year",
            "growth": "Expansion via medical sales reps, referral partners, and clinic multi-branch buyouts.",
            "color": ACCENT_GREEN
        },
        {
            "venture": "CA Practice Suite",
            "target": "Chartered Accountants",
            "model": "Tiered Firm Seat Licensing",
            "pricing": "₹12,000 – ₹36,000 / year",
            "growth": "Tiered by active client vaults, team audit seats, and automated notice parsing volume.",
            "color": ACCENT_CYAN
        },
        {
            "venture": "Shyam Automotive",
            "target": "Workshops & Dealerships",
            "model": "Multi-Bay Terminal Contracts",
            "pricing": "₹25,000 – ₹60,000 / year",
            "growth": "Contracted per service center; add-ons for parts QR stock audits and CRM retention.",
            "color": ACCENT_AMBER
        },
        {
            "venture": "EUDR Compliance",
            "target": "Agri & Timber Exporters",
            "model": "Consignment Audit Fees + Enterprise",
            "pricing": "₹50,000 – ₹2,50,000 / export contract",
            "growth": "B2B compliance pricing based on supply-chain complexity and deforestation audits.",
            "color": ACCENT_CYAN
        },
        {
            "venture": "Kisan Agri Platform",
            "target": "Agri-Corporates & FPOs",
            "model": "B2B Supply Intelligence API",
            "pricing": "Custom B2B SaaS Contracts",
            "growth": "Institutional data partnerships, mandi pricing feeds, and contract farming data access.",
            "color": ACCENT_GREEN
        }
    ]

    m_w = Inches(2.22)
    m_gap = Inches(0.158)
    m_top = Inches(2.15)
    m_h = Inches(4.7)

    for i, m in enumerate(models):
        m_left = Inches(0.8) + i * (m_w + m_gap)
        add_card(s8, m_left, m_top, m_w, m_h)

        tb = s8.shapes.add_textbox(m_left + Inches(0.15), m_top + Inches(0.2), m_w - Inches(0.3), m_h - Inches(0.4))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = m["venture"]
        p1.font.name = FONT_TITLE
        p1.font.size = Pt(13)
        p1.font.bold = True
        p1.font.color.rgb = TEXT_WHITE
        p1.space_after = Pt(2)

        p2 = tf.add_paragraph()
        p2.text = m["target"].upper()
        p2.font.name = FONT_MAIN
        p2.font.size = Pt(8.5)
        p2.font.bold = True
        p2.font.color.rgb = m["color"]
        p2.space_after = Pt(12)

        p3 = tf.add_paragraph()
        p3.text = "COMMERCIAL MODEL:"
        p3.font.name = FONT_MAIN
        p3.font.size = Pt(8.5)
        p3.font.bold = True
        p3.font.color.rgb = TEXT_MUTED
        p3.space_after = Pt(2)

        p4 = tf.add_paragraph()
        p4.text = m["model"]
        p4.font.name = FONT_MAIN
        p4.font.size = Pt(10)
        p4.font.bold = True
        p4.font.color.rgb = TEXT_SILVER
        p4.space_after = Pt(12)

        p5 = tf.add_paragraph()
        p5.text = "INDICATIVE PRICING:"
        p5.font.name = FONT_MAIN
        p5.font.size = Pt(8.5)
        p5.font.bold = True
        p5.font.color.rgb = TEXT_MUTED
        p5.space_after = Pt(2)

        p6 = tf.add_paragraph()
        p6.text = m["pricing"]
        p6.font.name = FONT_MAIN
        p6.font.size = Pt(10.5)
        p6.font.bold = True
        p6.font.color.rgb = ACCENT_AMBER
        p6.space_after = Pt(12)

        p7 = tf.add_paragraph()
        p7.text = "EXPANSION LEVER:"
        p7.font.name = FONT_MAIN
        p7.font.size = Pt(8.5)
        p7.font.bold = True
        p7.font.color.rgb = TEXT_MUTED
        p7.space_after = Pt(2)

        p8 = tf.add_paragraph()
        p8.text = m["growth"]
        p8.font.name = FONT_MAIN
        p8.font.size = Pt(9.2)
        p8.font.color.rgb = TEXT_SILVER

    # =========================================================================
    # SLIDE 9: WHAT WE WANT TO BUILD NEXT (Disciplined Execution)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(
        s9,
        badge_text="Execution Roadmap",
        title_text="The Next Milestone Isn't Five More Products. It's Commercial Proof.",
        subtitle_text="A disciplined venture studio does not spread capital blindly. We allocate engineering and sales based on proven customer pull.",
        slide_num=9
    )

    roadmap_blocks = [
        {
            "phase": "MILESTONE 01",
            "title": "Scale Lead Traction",
            "focus": "Doctor Diary Growth",
            "points": [
                "• Expand from 1 to 10 paying polyclinics in central regional clusters.",
                "• Harden front-desk WhatsApp queue bot & kiosk hardware integration.",
                "• Measure daily retention, queue volume, and doctor NPS."
            ],
            "color": ACCENT_GREEN
        },
        {
            "phase": "MILESTONE 02",
            "title": "Structured Pilot Alliances",
            "focus": "CA & Compliance Hardening",
            "points": [
                "• Secure 5 structured pilot engagements with marquee CA firms.",
                "• Deploy EUDR traceability prototype with 2 active timber/agri exporters.",
                "• Validate willingness to pay upfront annual retainer fees."
            ],
            "color": ACCENT_CYAN
        },
        {
            "phase": "MILESTONE 03",
            "title": "Commercial Distribution",
            "focus": "Franchise & Partner Channels",
            "points": [
                "• Partner with medical supply reps and garage equipment distributors.",
                "• Establish white-glove onboarding playbooks for non-metro business owners.",
                "• Lock in multi-city exclusivity agreements with regional operators."
            ],
            "color": ACCENT_AMBER
        },
        {
            "phase": "MILESTONE 04",
            "title": "Evidence-Based Spin-Outs",
            "focus": "Capital & Entity Allocation",
            "points": [
                "• Reinvest studio cash flows only into ventures with demonstrated unit economics.",
                "• Spin out high-growth ventures into independent venture-backed entities.",
                "• Retain studio ownership and recurring core engineering dividends."
            ],
            "color": ACCENT_CYAN
        }
    ]

    r_w = Inches(2.78)
    r_gap = Inches(0.2)
    r_top = Inches(2.15)
    r_h = Inches(4.7)

    for i, rb in enumerate(roadmap_blocks):
        r_left = Inches(0.8) + i * (r_w + r_gap)
        add_card(s9, r_left, r_top, r_w, r_h)

        tb = s9.shapes.add_textbox(r_left + Inches(0.2), r_top + Inches(0.25), r_w - Inches(0.4), r_h - Inches(0.5))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = rb["phase"]
        p1.font.name = FONT_MAIN
        p1.font.size = Pt(9.5)
        p1.font.bold = True
        p1.font.color.rgb = rb["color"]
        p1.space_after = Pt(2)

        p2 = tf.add_paragraph()
        p2.text = rb["title"]
        p2.font.name = FONT_TITLE
        p2.font.size = Pt(13)
        p2.font.bold = True
        p2.font.color.rgb = TEXT_WHITE
        p2.space_after = Pt(2)

        p3 = tf.add_paragraph()
        p3.text = rb["focus"]
        p3.font.name = FONT_MAIN
        p3.font.size = Pt(10)
        p3.font.bold = True
        p3.font.color.rgb = ACCENT_CYAN
        p3.space_after = Pt(14)

        for pt in rb["points"]:
            p_pt = tf.add_paragraph()
            p_pt.text = pt
            p_pt.font.name = FONT_MAIN
            p_pt.font.size = Pt(9.5)
            p_pt.font.color.rgb = TEXT_SILVER
            p_pt.space_after = Pt(8)

    # =========================================================================
    # SLIDE 10: THE STRATEGIC CLOSE & PARTNERSHIP CALL
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_header(
        s10,
        badge_text="Strategic Partnership Call",
        title_text="The Next Great Industry Software Company Begins With an Ordinary Problem.",
        subtitle_text="We have proven that we build and deploy. We are looking for the right strategic partners to scale durable software ventures.",
        slide_num=10
    )

    left_f = add_card(s10, Inches(0.8), Inches(2.15), Inches(4.3), Inches(4.7), CARD_BORDER_ACCENT, CARD_BG)

    photo_path = "public/chetan_profile_photo.png"
    if os.path.exists(photo_path):
        s10.shapes.add_picture(photo_path, Inches(1.1), Inches(2.45), width=Inches(1.3))

    tb_f = s10.shapes.add_textbox(Inches(2.55), Inches(2.45), Inches(2.35), Inches(1.4))
    tf_f = tb_f.text_frame
    tf_f.word_wrap = True
    tf_f.margin_left = tf_f.margin_right = tf_f.margin_top = tf_f.margin_bottom = 0

    p_f1 = tf_f.paragraphs[0]
    p_f1.text = "Chetan Pratap"
    p_f1.font.name = FONT_TITLE
    p_f1.font.size = Pt(16)
    p_f1.font.bold = True
    p_f1.font.color.rgb = TEXT_WHITE
    p_f1.space_after = Pt(2)

    p_f2 = tf_f.add_paragraph()
    p_f2.text = "FOUNDER & MANAGING DIRECTOR"
    p_f2.font.name = FONT_MAIN
    p_f2.font.size = Pt(8.5)
    p_f2.font.bold = True
    p_f2.font.color.rgb = ACCENT_CYAN
    p_f2.space_after = Pt(4)

    p_f3 = tf_f.add_paragraph()
    p_f3.text = "Pratwi Solutions Pvt. Ltd.\nSystems Architect & Studio Lead"
    p_f3.font.name = FONT_MAIN
    p_f3.font.size = Pt(9.5)
    p_f3.font.color.rgb = TEXT_SILVER

    tb_fn = s10.shapes.add_textbox(Inches(1.1), Inches(3.95), Inches(3.7), Inches(2.7))
    tf_fn = tb_fn.text_frame
    tf_fn.word_wrap = True
    tf_fn.margin_left = tf_fn.margin_right = tf_fn.margin_top = tf_fn.margin_bottom = 0

    p_fn1 = tf_fn.paragraphs[0]
    p_fn1.text = "BACKGROUND & EXECUTION"
    p_fn1.font.name = FONT_MAIN
    p_fn1.font.size = Pt(9)
    p_fn1.font.bold = True
    p_fn1.font.color.rgb = TEXT_MUTED
    p_fn1.space_after = Pt(4)

    p_fn2 = tf_fn.add_paragraph()
    p_fn2.text = (
        "• Hands-on technical founder who architected and deployed all 5 venture software kernels.\n"
        "• Track record of extreme capital efficiency: functional multi-tenant SaaS built without outside institutional dilution.\n"
        "• 100% intellectual property, source code, and trademarks retained under Pratwi Solutions Holding Entity."
    )
    p_fn2.font.name = FONT_MAIN
    p_fn2.font.size = Pt(9.2)
    p_fn2.font.color.rgb = TEXT_SILVER
    p_fn2.space_after = Pt(10)

    p_fn3 = tf_fn.add_paragraph()
    p_fn3.text = "DIRECT CONTACT:"
    p_fn3.font.name = FONT_MAIN
    p_fn3.font.size = Pt(9)
    p_fn3.font.bold = True
    p_fn3.font.color.rgb = ACCENT_GREEN
    p_fn3.space_after = Pt(2)

    p_fn4 = tf_fn.add_paragraph()
    p_fn4.text = "chetanpratap1996@gmail.com  |  naturexpress.in"
    p_fn4.font.name = FONT_MAIN
    p_fn4.font.size = Pt(9.5)
    p_fn4.font.bold = True
    p_fn4.font.color.rgb = TEXT_WHITE

    # Right Column: 3 Partnership Tracks
    right_card_f = add_card(s10, Inches(5.35), Inches(2.15), Inches(7.183), Inches(4.7))

    tb_rt = s10.shapes.add_textbox(Inches(5.65), Inches(2.35), Inches(6.583), Inches(4.3))
    tf_rt = tb_rt.text_frame
    tf_rt.word_wrap = True
    tf_rt.margin_left = tf_rt.margin_right = tf_rt.margin_top = tf_rt.margin_bottom = 0

    p_r_head = tf_rt.paragraphs[0]
    p_r_head.text = "WHO WE WELCOME INTO THE VENTURE STUDIO:"
    p_r_head.font.name = FONT_MAIN
    p_r_head.font.size = Pt(10.5)
    p_r_head.font.bold = True
    p_r_head.font.color.rgb = ACCENT_CYAN
    p_r_head.space_after = Pt(12)

    tracks = [
        {
            "badge": "TRACK 01  ·  DOMAIN OPERATORS",
            "title": "Clinical Directors, Senior CAs & Garage Network Owners",
            "desc": "If you manage a business in healthcare, automotive, tax, or agriculture with captive customer access—partner with us to deploy and co-own specialized vertical software without building from scratch.",
            "color": ACCENT_GREEN
        },
        {
            "badge": "TRACK 02  ·  COMMERCIAL DISTRIBUTION PARTNERS",
            "title": "Territory Master Franchisees & B2B Channel Sales",
            "desc": "We provide battle-tested software, white-glove onboarding collateral, and SLA infrastructure. You drive local customer relationships and retain high-margin recurring software revenues.",
            "color": ACCENT_CYAN
        },
        {
            "badge": "TRACK 03  ·  STRATEGIC VALUE INVESTORS",
            "title": "Capital Partners Backing Real-Economy Software",
            "desc": "Participate in a diversified portfolio of vertical SaaS assets with proven code, zero speculative tech burn, founder control, and compounding equity value across multiple verticals.",
            "color": ACCENT_AMBER
        }
    ]

    for tr in tracks:
        p_tb = tf_rt.add_paragraph()
        p_tb.text = tr["badge"]
        p_tb.font.name = FONT_MAIN
        p_tb.font.size = Pt(8.5)
        p_tb.font.bold = True
        p_tb.font.color.rgb = tr["color"]
        p_tb.space_after = Pt(2)

        p_tt = tf_rt.add_paragraph()
        p_tt.text = tr["title"]
        p_tt.font.name = FONT_TITLE
        p_tt.font.size = Pt(11.5)
        p_tt.font.bold = True
        p_tt.font.color.rgb = TEXT_WHITE
        p_tt.space_after = Pt(4)

        p_td = tf_rt.add_paragraph()
        p_td.text = tr["desc"]
        p_td.font.name = FONT_MAIN
        p_td.font.size = Pt(9.2)
        p_td.font.color.rgb = TEXT_SILVER
        p_td.space_after = Pt(12)

    prs.save(output_path)
    print(f"Presentation successfully saved to {output_path}")

if __name__ == "__main__":
    create_deck("Pratwi_Solutions_Pitch_Deck_Master.pptx")
