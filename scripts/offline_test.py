import os
os.environ["TRANSFORMERS_OFFLINE"] = "1"

from transformers import pipeline
from sentence_transformers import SentenceTransformer

print("Loading models in OFFLINE mode...")

embedder = SentenceTransformer("all-MiniLM-L6-v2")
summarizer = pipeline("summarization", model="t5-small")
qa = pipeline("question-answering", model="distilbert-base-cased-distilled-squad")

print("Offline models loaded successfully!")
