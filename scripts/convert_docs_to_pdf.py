import os
import win32com.client

def convert_to_pdf(doc_path, pdf_path):
    abs_doc = os.path.abspath(doc_path)
    abs_pdf = os.path.abspath(pdf_path)
    
    print(f"Opening Word to convert: {abs_doc}")
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    
    try:
        doc = word.Documents.Open(abs_doc, ReadOnly=True)
        # wdFormatPDF = 17
        doc.SaveAs2(abs_pdf, FileFormat=17)
        doc.Close(False)
        print(f"Successfully converted to PDF: {abs_pdf}")
    except Exception as e:
        print(f"Error converting {doc_path}: {e}")
        raise e
    finally:
        word.Quit()

if __name__ == "__main__":
    files = [
        ("Doctor_Diary_Enterprise_Master_Report.docx", "Doctor_Diary_Enterprise_Master_Report.pdf"),
        ("Indore_Enterprise_Top15_Target_Dossier.docx", "Indore_Enterprise_Top15_Target_Dossier.pdf")
    ]
    for d, p in files:
        convert_to_pdf(d, p)
