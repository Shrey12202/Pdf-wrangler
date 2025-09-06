# src/extract.py
import os
import pdfplumber

def extract_text_from_pdfs(folder_path: str) -> dict:
    
    pdf_texts = {}

    for fname in os.listdir(folder_path):
        if fname.lower().endswith(".pdf"):
            fpath = os.path.join(folder_path, fname)
            try:
                with pdfplumber.open(fpath) as pdf:
                    text = ""
                    for page in pdf.pages:
                        page_text = page.extract_text() or ""
                        text += page_text + "\n"
                    pdf_texts[fname] = text.strip()
            except Exception as e:
                print(f"⚠️ Error reading {fname}: {e}")

    return pdf_texts
