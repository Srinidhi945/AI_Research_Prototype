from transformers import pipeline

summarizer = pipeline("summarization", model="t5-small")

text = """
Artificial intelligence has shown significant progress in recent years.
This paper explores deep learning models for healthcare applications.
"""

summary = summarizer(text, max_length=50, min_length=20, do_sample=False)
print(summary[0]["summary_text"])
