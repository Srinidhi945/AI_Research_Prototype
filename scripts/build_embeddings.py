import pandas as pd
import pickle
from sentence_transformers import SentenceTransformer

DATA_PATH = "data/papers.csv"
EMB_PATH = "data/embeddings.pkl"

if __name__ == "__main__":
    print("Loading papers...")
    df = pd.read_csv(DATA_PATH)

    texts = df["abstract"].astype(str).tolist()

    print("Loading embedding model...")
    model = SentenceTransformer("all-MiniLM-L6-v2")

    print("Generating embeddings...")
    embeddings = model.encode(
        texts,
        show_progress_bar=True,
        batch_size=16
    )

    with open(EMB_PATH, "wb") as f:
        pickle.dump(embeddings, f)

    print(f"Saved embeddings to {EMB_PATH}")
