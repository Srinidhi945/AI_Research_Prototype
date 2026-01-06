import sys
import os

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)

from scripts.pdf_utils import extract_text_from_pdf
from scripts.full_summarize import structured_full_summary

pdf_path = os.path.join(PROJECT_ROOT, "data", "sample.pdf")

text = extract_text_from_pdf(pdf_path)
summary = structured_full_summary(text)

for section, content in summary.items():
    print(f"\n=== {section} ===")
    print(content)
