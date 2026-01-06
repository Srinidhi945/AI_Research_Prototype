from transformers import pipeline

summarizer = pipeline(
    "summarization",
    model="t5-small",
    device=-1
)

def summarize_text(text):
    """
    Safe summarization for CPU + small models.
    """

    # HARD truncate input
    words = text.split()
    if len(words) > 200:
        text = " ".join(words[:200])

    result = summarizer(text, do_sample=False)
    return result[0]["summary_text"]
