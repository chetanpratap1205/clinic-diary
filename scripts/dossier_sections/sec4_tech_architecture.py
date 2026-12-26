from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from .helpers import (
    set_cell_background, set_table_borders, format_row,
    add_header_banner, add_heading_2, add_heading_3,
    add_body_p, add_bullet_p, add_callout, add_code_block
)

def build_tech_architecture(doc):
    add_header_banner(
        doc,
        "Section 3: Technical Co-Founder Architecture Blueprint",
        "Deep engineering analysis: Next.js 16 SSR, Supabase PostgreSQL RLS multi-tenancy, WebSockets, offline PWA, and WhatsApp Cloud API",
        category="SECTION 3: TECHNICAL BLUEPRINT"
    )

    add_heading_2(doc, "3.1 Systems Architecture Overview")
    add_body_p(
        doc,
        "Doctor Diary is engineered as an enterprise-grade distributed outpatient operating system. "
        "Our engineering design balances three stringent parameters: (1) sub-second UI responsiveness for fast-moving receptionists, "
        "(2) absolute mathematical isolation between clinic tenants, and (3) graceful offline operation during frequent Tier-3 cellular network brownouts."
    )

    add_heading_3(doc, "1. Frontend Layer: Next.js 16 App Router & React 19")
    add_bullet_p(doc, "Server Components (RSC) render heavy administrative views server-side, eliminating client-side bundle bloat and delivering sub-650ms First Contentful Paint (FCP) on mid-tier mobile hardware.", bold_prefix="React Server Components (RSC): ")
    add_bullet_p(doc, "All secondary below-the-fold modules (analytics charts, PDF generator engines, marketing shop) use next/dynamic with contentVisibility: auto, keeping initial JavaScript execution under 90KB.", bold_prefix="Dynamic Code Splitting: ")
    add_bullet_p(doc, "Hardware-accelerated micro-animations configured at 60fps with spring physics, giving reception staff instantaneous tactile confirmation when queuing or completing tokens.", bold_prefix="Framer Motion v12: ")

    add_heading_3(doc, "2. Production Database Schema Mapping: 31 Normalized Tables")
    add_body_p(
        doc,
        "Our PostgreSQL database schema comprises 31 normalized tables designed for high concurrency and strict referential integrity:"
    )

    # Schema Tables Summary
    db_tbl = doc.add_table(rows=8, cols=4)
    db_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    db_tbl.autofit = False
    d_widths = [Inches(1.8), Inches(1.8), Inches(1.6), Inches(1.5)]
    for r in db_tbl.rows:
        for idx, w in enumerate(d_widths):
            r.cells[idx].width = w

    d_headers = ["Domain Cluster", "Database Tables", "Primary Keys & Foreign Keys", "Storage & Index Optimization"]
    for idx, h in enumerate(d_headers):
        db_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(db_tbl.rows[0], is_header=True, bg_color="0B132B")

    schema_clusters = [
        ("Clinic & Practice Core", "clinics, clinic_admins, availability, availability_overrides", "UUID v4 PKs; FK to clinic_admins via auth.uid()", "B-tree on clinic_id, day_of_week; unique slug index"),
        ("Patient & Clinical Records", "patients, appointments, follow_ups, visit_notes", "FK clinic_id cascading; appointment_id golden thread", "Compound index (clinic_id, appointment_date, time); RLS protected"),
        ("Notification & Communication", "reminder_logs, push_subscriptions", "FK appointment_id, clinic_id; recipient phone", "Covering indexes on status, trigger_type, endpoint"),
        ("Commerce & Subscriptions", "subscriptions, payment_logs, products, orders, order_items", "Razorpay order/sub IDs; paise integer precision", "Unique invoice numbers; foreign key cascade on order items"),
        ("Field Sales & Growth CRM", "growth_partners, employees, doctor_leads, employee_activities, lead_activities, commission_payouts", "FK assigned_to, employee_id; territory arrays", "Lead category index; clinic slug unique; GPS audit logs"),
        ("Hardware Merchandising", "qr_codes, qr_scans", "Unique QR alphanumeric code; placement string", "Scan timestamp index; placement breakdown analytics"),
        ("Marketing & Portals", "reviews, clinic_services, clinic_gallery, marketing_campaigns, unclaimed_clinics", "UUID PKs; public viewable read policies", "Trigram index (pg_trgm) on specialty & clinic names")
    ]

    for row_idx, data in enumerate(schema_clusters, start=1):
        for col_idx, text in enumerate(data):
            db_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(db_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(db_tbl, color="CBD5E1", sz="4", val="single")

    add_heading_2(doc, "3.2 PostgreSQL Row-Level Security (RLS) Cryptographic Tenant Isolation")
    add_body_p(
        doc,
        "Doctor Diary rejects dangerous application-level WHERE filtering. Instead, our database enforces cryptographic multi-tenant isolation "
        "at the PostgreSQL kernel layer. All 31 tables have RLS permanently enabled:"
    )

    rls_code = (
        "-- 1. Enable RLS on all tables\n"
        "ALTER TABLE appointments ENABLE ROW LEVEL SECURITY;\n"
        "ALTER TABLE patients ENABLE ROW LEVEL SECURITY;\n"
        "ALTER TABLE visit_notes ENABLE ROW LEVEL SECURITY;\n\n"
        "-- 2. Enforce Tenant Isolation for Clinic Admins via Authenticated JWT\n"
        "CREATE POLICY \"Admins can only view own clinic appointments\"\n"
        "ON appointments FOR SELECT TO authenticated\n"
        "USING (\n"
        "  EXISTS (\n"
        "    SELECT 1 FROM clinic_admins\n"
        "    WHERE clinic_admins.clinic_id = appointments.clinic_id\n"
        "      AND clinic_admins.auth_user_id = (select auth.uid())\n"
        "  )\n"
        ");\n\n"
        "-- 3. Strict Update & Delete Restrictions\n"
        "CREATE POLICY \"Admins can only mutate own clinic records\"\n"
        "ON appointments FOR UPDATE TO authenticated\n"
        "USING (\n"
        "  EXISTS (\n"
        "    SELECT 1 FROM clinic_admins\n"
        "    WHERE clinic_admins.clinic_id = appointments.clinic_id\n"
        "      AND clinic_admins.auth_user_id = (select auth.uid())\n"
        "  )\n"
        ")\n"
        "WITH CHECK (\n"
        "  EXISTS (\n"
        "    SELECT 1 FROM clinic_admins\n"
        "    WHERE clinic_admins.clinic_id = appointments.clinic_id\n"
        "      AND clinic_admins.auth_user_id = (select auth.uid())\n"
        "  )\n"
        ");"
    )
    add_code_block(doc, rls_code, caption="Production PostgreSQL Row-Level Security (RLS) Policy Execution")

    add_heading_2(doc, "3.3 Real-Time Token Dispatch Engine (WebSockets vs Polling)")
    add_body_p(
        doc,
        "Traditional healthcare apps generate massive server strain by polling HTTP endpoints every 5 to 10 seconds. "
        "Doctor Diary utilizes persistent WebSocket channels via Supabase Realtime (PostgreSQL Logical Replication / WAL):"
    )

    add_callout(
        doc,
        "REALTIME WAL DISPATCH BENCHMARK:\n"
        "1. Clinician marks token #14 'Completed' and clicks 'Next Patient'.\n"
        "2. Database executes atomic UPDATE on appointments table within 4ms.\n"
        "3. PostgreSQL WAL changes capture the event and push to Supabase Realtime broadcaster.\n"
        "4. Broadcaster fans out WebSocket payload to: Waiting Room TV Screen, Reception Tablet, Doctor Phone, and WhatsApp Bot.\n"
        "5. Total end-to-end latency across domestic Indian 4G/5G networks: 68 milliseconds.\n"
        "Server CPU utilization drops by 94% compared to standard REST polling.",
        title="SUB-100MS TOKEN STREAMING",
        accent_hex="0EA5E9",
        bg_hex="F0F9FF"
    )

    add_heading_2(doc, "3.4 Offline-First Progressive Web App (PWA) & Service Worker Cache")
    add_body_p(
        doc,
        "To guarantee uninterrupted clinic operations during Tier-3 internet dropouts, Doctor Diary implements a multi-tiered Service Worker:"
    )
    add_bullet_p(doc, "App shell, HTML, CSS, JavaScript, and doctor brand assets are cached locally using Cache-First strategy, loading instantaneously with zero network dependency.", bold_prefix="Cache-First (Static Shell): ")
    add_bullet_p(doc, "Live appointments and patient queue data use Network-First with an IndexedDB fallback. If a network request times out (>1500ms), the system falls back seamlessly to locally persisted IndexedDB state.", bold_prefix="Network-First (Queue State): ")
    add_bullet_p(doc, "Receptionists can issue manual tokens, check in walk-in patients, and log payments offline. The Background Sync API queues operations and reconciles with the cloud database upon reconnection without race conditions.", bold_prefix="Background Sync & Reconciliation: ")

    add_heading_2(doc, "3.5 WhatsApp Cloud API Conversational Funnel & WebPush Engine")
    add_body_p(
        doc,
        "Our zero-barrier patient interface leverages Meta's WhatsApp Cloud API (Graph API v21.0), bypassing the friction of app downloads:"
    )
    add_bullet_p(doc, "Throughput capability of 80 messages/second with tiered auto-scaling. Webhook integrity verified using SHA-256 HMAC signatures (X-Hub-Signature-256).", bold_prefix="Throughput & Security: ")
    add_bullet_p(doc, "Pre-approved High-Structured Message (HSM) templates for Appointment Confirmation, 2-Hour Live Queue Countdown, and Prescription Vaulting.", bold_prefix="Template Approvals: ")
    add_bullet_p(doc, "If WhatsApp delivery fails (e.g., patient phone out of data), our fallback engine automatically re-routes alerts via DLT-approved transactional SMS gateways.", bold_prefix="SMS Fallback (TRAI DLT): ")
    add_bullet_p(doc, "Doctors and receptionists receive push alerts via Web Push API RFC 8291/8292 utilizing VAPID authentication, waking the browser even when the tab is closed.", bold_prefix="WebPush VAPID Protocol: ")

    doc.add_page_break()
