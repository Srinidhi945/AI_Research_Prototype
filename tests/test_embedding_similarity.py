from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "Artificial intelligence in healthcare",
    "Deep learning for medical imaging"
]

embeddings = model.encode(sentences)

similarity = cosine_similarity([embeddings[0]], [embeddings[1]])
print("Similarity:", similarity[0][0])
