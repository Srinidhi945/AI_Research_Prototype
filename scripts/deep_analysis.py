import os
import requests

from scripts.pdf_utils import extract_text_from_pdf
from scripts.chunking import chunk_text
from scripts.full_summarize import structured_full_summary
from scripts.rag_qa import answer_question_full_paper


def run_deep_analysis(pdf_url, question=None):
    """
    Runs full-paper deep analysis:
    - Structured summary
    - Retrieval-based Q&A (optional)
    """

    if not os.path.exists("data"):
        os.makedirs("data")

    pdf_path = "data/temp.pdf"

    # ---- Download PDF ----
    response = requests.get(pdf_url)
    with open(pdf_path, "wb") as f:
        f.write(response.content)

    # ---- Extract text ----
    full_text = extract_text_from_pdf(pdf_path)

    # ---- Chunk text ----
    chunks = chunk_text(full_text)

    # ---- Structured summary ----
    structured_summary = structured_full_summary(full_text)

    # ---- Optional RAG Q&A ----
    answer = None
    related_questions = []

    if question and question.strip():
        answer, related_questions = answer_question_full_paper(
            chunks, question
        )

    return structured_summary, answer, related_questions
