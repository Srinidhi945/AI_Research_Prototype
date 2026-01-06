from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "Artificial intelligence in healthcare",
    "Deep learning for medical imaging"
]

embeddings = model.encode(sentences)
print("Embedding shape:", embeddings.shape)
