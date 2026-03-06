import pytesseract
from pdf2image import convert_from_path

pytesseract.pytesseract.tesseract_cmd = r'/opt/homebrew/bin/tesseract'

def extract_text_from_scanned_pdf(pdf_path):

    images = convert_from_path(pdf_path,dpi=200,poppler_path=r'/opt/homebrew/bin')

    full_text = ""

    for img in images:
        text = pytesseract.image_to_string(img)
        full_text += text

    return full_text