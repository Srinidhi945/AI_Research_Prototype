import sys
import os

# ---- ADD PROJECT ROOT TO PATH ----
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)

from scripts.pdf_utils import extract_text_from_pdf
from scripts.chunking import chunk_text

pdf_path = os.path.join(PROJECT_ROOT, "data", "sample.pdf")

text = extract_text_from_pdf(pdf_path)
chunks = chunk_text(text)

print("Total chunks:", len(chunks))
print("\n--- FIRST CHUNK ---\n")
print(chunks[0][:800])
