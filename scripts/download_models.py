from transformers import pipeline
from sentence_transformers import SentenceTransformer

print("Downloading embedding model...")
embedder = SentenceTransformer("all-MiniLM-L6-v2")

print("Downloading summarization model...")
summarizer = pipeline(
    "summarization",
    model="t5-small"
)

print("Downloading QA model...")
qa = pipeline(
    "question-answering",
    model="distilbert-base-cased-distilled-squad"
)

print("All models downloaded successfully!")
