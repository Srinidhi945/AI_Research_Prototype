def chunk_text(text, chunk_size=250, overlap=50):
    """
    Splits text into overlapping chunks (token-safe for small models).
    """
    words = text.split()
    chunks = []

    start = 0
    total_words = len(words)

    while start < total_words:
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start = end - overlap

        if start < 0:
            start = 0

    return chunks
