import pdfplumber
import spacy


def extract_text_from_pdf(pdf_path):
    test = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text+=page.extract_text()+"\n"
    return text.strip()        