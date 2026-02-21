# src/utils_text_extract.py

"""
Utility functions for extracting text from resumes
(PDF, DOCX, scanned PDFs)
"""

import fitz  # PyMuPDF
import docx2txt
import pytesseract
from PIL import Image
import io
import os

# --------------------------------------------------
# IMPORTANT: Tesseract Location (Windows)
# --------------------------------------------------

# Make sure this path matches where tesseract is installed on your PC
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# --------------------------------------------------
# PDF TEXT EXTRACTION (WITH OCR FALLBACK)
# --------------------------------------------------

def extract_text_from_pdf(pdf_path):
    """Extract text from PDF. If text layer missing, fall back to OCR."""
    text = ""

    try:
        with fitz.open(pdf_path) as doc:
            for page in doc:
                page_text = page.get_text()

                if page_text and page_text.strip():
                    # Normal digital PDF
                    text += page_text + "\n"
                else:
                    # Image/scanned PDF → use OCR
                    pix = page.get_pixmap()
                    img = Image.open(io.BytesIO(pix.tobytes("png")))
                    ocr_text = pytesseract.image_to_string(img)
                    text += ocr_text + "\n"

    except Exception as e:
        print(f"[ERROR] Could not read PDF {pdf_path}: {e}")

    return text


# --------------------------------------------------
# DOCX EXTRACTION
# --------------------------------------------------

def extract_text_from_docx(docx_path):
    """Extract text from a Word document (.docx)."""
    try:
        text = docx2txt.process(docx_path)
        return text
    except Exception as e:
        print(f"[ERROR] Could not read DOCX {docx_path}: {e}")
        return ""


# --------------------------------------------------
# AUTO FILE TYPE DETECTION
# --------------------------------------------------

def extract_text(file_path):
    """Auto-detect file type and extract text accordingly."""

    if not os.path.exists(file_path):
        print(f"[ERROR] File does not exist: {file_path}")
        return ""

    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return extract_text_from_pdf(file_path)

    elif ext in [".docx", ".doc"]:
        return extract_text_from_docx(file_path)

    else:
        print(f"[WARNING] Unsupported file format: {ext}")
        return ""