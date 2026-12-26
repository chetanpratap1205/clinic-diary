from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from .helpers import (
    set_cell_background, set_table_borders, format_row,
    add_header_banner, add_heading_2, add_heading_3,
    add_body_p, add_bullet_p, add_callout
)

def build_roadmap_and_conclusion(doc):
    add_header_banner(
        doc,
        "Section 9: 24-Month Execution Roadmap, Capital Stewardship & Governance",
        "Disciplined phase-by-phase execution plan mapping capital directly to tangible commercial milestones and shared studio efficiency",
        category="SECTION 9: EXECUTION ROADMAP"
    )

    add_heading_2(doc, "9.1 Execution Phases & Commercial Gateways")

    # Roadmap Detailed Table
    rd_tbl = doc.add_table(rows=4, cols=4)
    rd_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    rd_tbl.autofit = False
    rd_widths = [Inches(1.6), Inches(1.5), Inches(1.8), Inches(1.8)]
    for r in rd_tbl.rows:
        for idx, w in enumerate(rd_widths):
            r.cells[idx].width = w

    rd_headers = ["Phase & Horizon", "Target Geographic Focus", "Key Commercial Deliverables", "Target Financial Milestone"]
    for idx, h in enumerate(rd_headers):
        rd_tbl.cell(0, idx).paragraphs[0].add_run(h)
    format_row(rd_tbl.rows[0], is_header=True, bg_color="0B132B")

    rd_data = [
        ("Phase 1: Foundation\n(Months 1 to 6)", 
         "Raipur, Bilaspur, Durg-Bhilai (Chhattisgarh Hub)", 
         "Scale from 1 to 250 active clinics; lock 3 regional polyclinic enterprise contracts; complete ABDM Milestone 2 certification.", 
         "₹56.5 Lakhs Annualized Run-Rate; operational breakeven on local hub."),
        ("Phase 2: Regional Hubs\n(Months 7 to 12)", 
         "Indore, Bhopal, Nagpur, Jabalpur (Central India)", 
         "Deploy 4 Territory Master Franchises; onboard 700 additional clinics; close 1 Corporate White-Label Hospital deployment.", 
         "₹2.45 Crore ARR; 46.9% operating EBITDA margin."),
        ("Phase 3: Scale & Buyouts\n(Months 13 to 24)", 
         "Pan-India Tier-2 Hubs (Patna, Varanasi, Lucknow, Jaipur)", 
         "2,500 active clinics; 250 polyclinics; 18 hospital white-label deals; 3 telemedicine enterprise partnerships (e.g., Medyseva scale).", 
         "₹13.32 Crore ARR; institutional Series-A readiness or dividend cash cow.")
    ]

    for row_idx, data in enumerate(rd_data, start=1):
        for col_idx, text in enumerate(data):
            rd_tbl.cell(row_idx, col_idx).paragraphs[0].add_run(text)
        format_row(rd_tbl.rows[row_idx], is_header=False, bg_color="F8FAFC" if row_idx % 2 == 1 else "FFFFFF")

    set_table_borders(rd_tbl, color="CBD5E1", sz="4", val="single")

    add_heading_2(doc, "9.2 Organizational Scaling & Lean Headcount Allocation")
    add_body_p(
        doc,
        "Doctor Diary enforces strict headcount efficiency, preventing the organizational bloat common in venture-funded startups:"
    )
    add_bullet_p(doc, "1 Lead Systems Architect (Co-Founder), 2 Full-Stack Next.js/Supabase Engineers, 1 ABDM/FHIR Protocol Specialist.", bold_prefix="Core Engineering Team (4 FTEs): ")
    add_bullet_p(doc, "1 Lead Onboarding Concierge + 4 Field Migration Specialists deployed for on-site clinic setup and 48-hr register digitizations.", bold_prefix="Customer Success & Concierge (5 FTEs): ")
    add_bullet_p(doc, "3 Regional Territory Managers managing master franchisees and polyclinic syndicates across MP, CG, and Vidarbha.", bold_prefix="Territory Franchise Management (3 FTEs): ")

    add_heading_2(doc, "9.3 Venture Studio Multiplier: The Pratwi Shared-Kernel Advantage")
    add_body_p(
        doc,
        "Doctor Diary is not an isolated startup bearing 100% of its corporate overhead. As part of Pratwi Solutions Pvt. Ltd.'s venture studio "
        "(modeled on Atomic VC and Zoho Corporation):"
    )
    add_bullet_p(doc, "Authentication, database connection pooling, WhatsApp Cloud API billing gateways, and payment reconciliation are shared across our portfolio (Shyam Auto, CA Enterprise, Kisan EUDR).", bold_prefix="Shared Core Infrastructure: ")
    add_bullet_p(doc, "Engineering costs are amortized across multiple commercial revenue engines, reducing Doctor Diary's effective R&D burn by 70%.", bold_prefix="70% R&D Burn Reduction: ")
    add_bullet_p(doc, "Profitable cash flow generated from Doctor Diary directly finances further studio expansion without diluting equity prematurely.", bold_prefix="Self-Funding Growth: ")

    add_heading_2(doc, "9.4 Concluding Co-Founder Declaration")
    add_body_p(
        doc,
        "India's outpatient healthcare infrastructure stands at an unprecedented inflection point. As paper registers collapse under patient volume "
        "and the National Health Authority enforces mandatory ABDM compliance, independent clinicians and polyclinic operators are actively searching "
        "for a trustworthy, sovereign operating system. By honoring the clinician's speed through paper-Rx preservation, delivering frictionless WhatsApp queue tokens, "
        "and monetizing high-ticket enterprise contracts, Doctor Diary is uniquely positioned to become the undisputed market leader across Tier-2 and Tier-3 India."
    )

    add_callout(
        doc,
        "ARCHITECTURAL CERTIFICATION:\n"
        "This master strategic dossier represents the verified, auditable architecture of Doctor Diary v2.8. "
        "All database schemas, RLS policies, mathematical models, and enterprise commercial structures documented herein are active, "
        "operational, and ready for institutional deployment.\n\n"
        "Respectfully submitted,\n"
        "Technical Co-Founder & Systems Architecture Group\n"
        "Pratwi Solutions Pvt. Ltd.",
        title="INSTITUTIONAL SIGN-OFF & CERTIFICATION",
        accent_hex="10B981",
        bg_hex="ECFDF5"
    )
