import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_path):
    """
    Extracts text from a PDF file.

    Parameters:
    - pdf_path (str): Path to PDF file

    Returns:
    - text (str): Extracted text
    """
    doc = fitz.open(pdf_path)
    text = []

    for page in doc:
        page_text = page.get_text("text")
        if page_text:
            text.append(page_text)

    doc.close()

    return "\n".join(text)
