import sys
import os

# ---- ADD PROJECT ROOT TO PYTHON PATH ----
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)

from scripts.pdf_utils import extract_text_from_pdf

# ---- USE A REAL PDF PATH ----
pdf_path = os.path.join(PROJECT_ROOT, "data", "sample.pdf")

text = extract_text_from_pdf(pdf_path)

print("Extracted text length:", len(text))
print(text[:1000])
