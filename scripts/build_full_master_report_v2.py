import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Ensure scripts directory is on path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from dossier_sections.sec1_cover_and_memo import build_cover_and_memo
from dossier_sections.sec2_strategic_context import build_strategic_context
from dossier_sections.sec3_market_sizing import build_market_sizing
from dossier_sections.sec4_tech_architecture import build_tech_architecture
from dossier_sections.sec5_abdm_and_dpdp import build_abdm_and_dpdp
from dossier_sections.sec6_commercial_plans import build_commercial_plans
from dossier_sections.sec7_enterprise_deep_dive import build_enterprise_deep_dive
from dossier_sections.sec8_financial_and_unit_economics import build_financial_and_unit_economics
from dossier_sections.sec9_gtm_and_moats import build_gtm_and_moats
from dossier_sections.sec10_roadmap_and_conclusion import build_roadmap_and_conclusion

def build_complete_dossier():
    doc = Document()

    # Configure Margins and Header/Footer
    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(0.85)
        section.right_margin = Inches(0.85)
        section.different_first_page_header_footer = True

        # Running Header for subsequent pages
        header = section.header
        p_hdr = header.paragraphs[0]
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_hdr = p_hdr.add_run("DOCTOR DIARY  |  ENTERPRISE MASTER STRATEGIC DOSSIER (MCKINSEY-GRADE)  |  CONFIDENTIAL")
        r_hdr.font.name = "Calibri"
        r_hdr.font.size = Pt(8)
        r_hdr.font.color.rgb = RGBColor(148, 163, 184)

        # Running Footer
        footer = section.footer
        p_ftr = footer.paragraphs[0]
        p_ftr.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r_ftr = p_ftr.add_run("PRATWI SOLUTIONS PVT. LTD. · VENTURE STUDIO DIVISION · STRICTLY CONFIDENTIAL // C-SUITE EYES ONLY")
        r_ftr.font.name = "Calibri"
        r_ftr.font.size = Pt(8)
        r_ftr.font.color.rgb = RGBColor(148, 163, 184)

    print("Building Section 1: Cover Page, Executive Memo & TOC...")
    build_cover_and_memo(doc)

    print("Building Section 2: Clinical Diagnostics & Specialty Economics...")
    build_strategic_context(doc)

    print("Building Section 3: Econometric Market Sizing (TAM/SAM/SOM)...")
    build_market_sizing(doc)

    print("Building Section 4: Technical Co-Founder Architecture & RLS...")
    build_tech_architecture(doc)

    print("Building Section 5: ABDM Milestones & DPDP Act 2023...")
    build_abdm_and_dpdp(doc)

    print("Building Section 6: Commercial SaaS Packaging & Territory Locking...")
    build_commercial_plans(doc)

    print("Building Section 7: DEEP-DIVE: The Enterprise Plan Architecture...")
    build_enterprise_deep_dive(doc)

    print("Building Section 8: Financial Projections & 5-Year DCF P&L...")
    build_financial_and_unit_economics(doc)

    print("Building Section 9: GTM Playbook, Competitive Landscape & Moats...")
    build_gtm_and_moats(doc)

    print("Building Section 10: 24-Month Roadmap, Governance & Certification...")
    build_roadmap_and_conclusion(doc)

    output_path = os.path.abspath("Doctor_Diary_Enterprise_Master_Report.docx")
    doc.save(output_path)
    print(f"SUCCESS: Master Report successfully saved to: {output_path}")

if __name__ == "__main__":
    build_complete_dossier()
