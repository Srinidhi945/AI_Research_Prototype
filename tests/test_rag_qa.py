import sys
import os

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)

from scripts.pdf_utils import extract_text_from_pdf
from scripts.chunking import chunk_text
from scripts.rag_qa import answer_question_full_paper

pdf_path = os.path.join(PROJECT_ROOT, "data", "sample.pdf")

text = extract_text_from_pdf(pdf_path)
chunks = chunk_text(text)

question = "What is the main contribution of this paper?"

answer, related = answer_question_full_paper(chunks, question)

print("QUESTION:", question)
print("ANSWER:", answer)
print("\nRELATED QUESTIONS:")
for q in related:
    print("-", q)
