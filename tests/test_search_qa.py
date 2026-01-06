import sys
import os

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)

from scripts.semantic_search import semantic_search
from scripts.qa_engine import answer_question

query = "deep learning for computer vision"
results = semantic_search(query, top_k=1)

paper = results.iloc[0]

print("\nSELECTED PAPER:")
print(paper["title"])

print("\nABSTRACT:")
print(paper["abstract"][:500], "...")

questions = [
    "What is the main objective of this paper?",
    "What methodology is used?",
    "What are the limitations?"
]

print("\nQ&A:")
for q in questions:
    print(f"\nQ: {q}")
    print("A:", answer_question(paper["abstract"], q))
