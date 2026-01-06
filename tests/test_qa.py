from transformers import pipeline

qa = pipeline("question-answering", model="distilbert-base-cased-distilled-squad")

context = """
This paper proposes a transformer-based model for text classification.
The model outperforms existing approaches but requires large datasets.
"""

question = "What model is proposed?"

result = qa(question=question, context=context)
print(result["answer"])
