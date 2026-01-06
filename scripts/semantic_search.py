import pandas as pd
import pickle
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

DATA_PATH = "data/papers.csv"
EMB_PATH = "data/embeddings.pkl"

model = SentenceTransformer("all-MiniLM-L6-v2")

def semantic_search(query, top_k=5):
    df = pd.read_csv(DATA_PATH)

    with open(EMB_PATH, "rb") as f:
        embeddings = pickle.load(f)

    query_embedding = model.encode([query])
    scores = cosine_similarity(query_embedding, embeddings)[0]

    top_indices = scores.argsort()[-top_k:][::-1]

    results = df.iloc[top_indices].copy()
    results["score"] = scores[top_indices]

    return results


if __name__ == "__main__":
    query = "Deep learning for computer vision"
    results = semantic_search(query)

    print("\nTop Results:\n")
    for _, row in results.iterrows():
        print(f"- {row['title']} (score: {row['score']:.3f})")
