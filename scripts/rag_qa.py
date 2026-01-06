from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from scripts.qa_engine import answer_question

embedder = SentenceTransformer("all-MiniLM-L6-v2")

QA_PROMPT_TEMPLATE = """
You are an AI research assistant.
Answer the question ONLY using the provided context.
If the answer is not explicitly present, say:
"The paper does not contain this information."

Context:
{context}

Question:
{question}

Answer:
"""


def format_prompt(context, question):
    return QA_PROMPT_TEMPLATE.format(
        context=context.strip(),
        question=question.strip()
    )


def suggest_related_questions(_):
    return [
        "What dataset is used?",
        "What evaluation metrics are applied?",
        "What are the key limitations?"
    ]


def answer_question_full_paper(chunks, question, top_k=5):
    # ---- Embed ----
    chunk_embeddings = embedder.encode(chunks, show_progress_bar=False)
    question_embedding = embedder.encode([question])

    similarities = cosine_similarity(question_embedding, chunk_embeddings)[0]
    top_indices = similarities.argsort()[-top_k:][::-1]

    collected_answers = []

    for idx in top_indices:
        chunk = chunks[idx]

        prompt_context = format_prompt(chunk, question)
        ans = answer_question(prompt_context, question)

        if ans and ans.strip():
            # filter trivial answers
            if len(ans.split()) >= 5:
                collected_answers.append(ans.strip())

    if not collected_answers:
        return (
            "The paper does not explicitly provide a detailed answer to this question.",
            suggest_related_questions(question)
        )

    # ---- Merge answers into explanation ----
    merged_answer = " ".join(
        list(dict.fromkeys(collected_answers))  # remove duplicates, preserve order
    )

    return merged_answer, suggest_related_questions(question)

