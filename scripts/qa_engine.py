from transformers import pipeline

# Load QA model once (offline, CPU)
qa_model = pipeline(
    "question-answering",
    model="distilbert-base-cased-distilled-squad"
)

def answer_question(context: str, question: str) -> str:
    if not context or not question:
        return "Invalid input."

    result = qa_model(
        question=question,
        context=context
    )

    return result.get("answer", "No answer found.")


# 🔹 Static test (only for verification)
if __name__ == "__main__":
    context = """
    This paper proposes a convolutional neural network for image classification.
    The model improves accuracy but requires large-scale labeled datasets.
    """

    questions = [
        "What model is proposed?",
        "What is the main limitation?"
    ]

    for q in questions:
        print(f"\nQ: {q}")
        print("A:", answer_question(context, q))
