from scripts.chunking import chunk_text
from scripts.summarize import summarize_text


def trim_sentences(text, max_sentences):
    sentences = [s.strip() for s in text.split(".") if s.strip()]
    return ". ".join(sentences[:max_sentences]) + "."


def structured_full_summary(full_text):
    """
    Generates a detailed structured summary (~15 lines total),
    using multi-chunk hierarchical summarization.
    """

    chunks = chunk_text(full_text)
    n = len(chunks)

    regions = {
        "Objective": chunks[: max(1, int(0.2 * n))],
        "Methodology": chunks[int(0.2 * n): int(0.5 * n)],
        "Results": chunks[int(0.5 * n): int(0.75 * n)],
        "Limitations": chunks[int(0.75 * n): int(0.9 * n)],
        "Conclusion": chunks[int(0.9 * n):]
    }

    keywords = {
        "Objective": ["objective", "goal", "aim", "propose", "motivation"],
        "Methodology": ["method", "architecture", "model", "attention", "layer"],
        "Results": ["result", "experiment", "evaluation", "bleu", "accuracy"],
        "Limitations": ["limitation", "challenge", "future"],
        "Conclusion": ["conclusion", "future work"]
    }

    # sentence budget per section (controls length)
    sentence_budget = {
        "Objective": 3,
        "Methodology": 5,
        "Results": 4,
        "Limitations": 2,
        "Conclusion": 2
    }

    summary = {}

    for section, section_chunks in regions.items():
        matched = []

        # pick up to 3 relevant chunks
        for chunk in section_chunks:
            if any(k in chunk.lower() for k in keywords[section]):
                matched.append(chunk)
            if len(matched) == 3:
                break

        # fallback if no keyword match
        if not matched and section_chunks:
            matched = section_chunks[:2]

        # summarize each chunk safely
        partial_summaries = [
            summarize_text(chunk) for chunk in matched
        ]

        combined = " ".join(partial_summaries)
        summary[section] = trim_sentences(
            combined,
            sentence_budget[section]
        )

    return summary
