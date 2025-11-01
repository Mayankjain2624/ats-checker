import pdfplumber
import spacy


def extract_text_from_pdf(pdf_path):
    # collect extracted text here
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text += page_text + "\n"
    return text.strip()
path="Mayank_s_Resume (22).pdf"
print(extract_text_from_pdf(path))