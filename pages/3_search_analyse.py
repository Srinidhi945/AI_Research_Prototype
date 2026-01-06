import streamlit as st
import sys
import os

# ---------------- PATH FIX ----------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# ---------------- IMPORTS ----------------
from scripts.semantic_search import semantic_search
from scripts.summarize import summarize_text
from scripts.qa_engine import answer_question
from scripts.deep_analysis import run_deep_analysis

# ---------------- PAGE TITLE ----------------
st.title("🔍 Search & Analyze Papers")

# ---------------- SESSION STATE ----------------
if "selected_paper" not in st.session_state:
    st.session_state.selected_paper = None

if "analysis_mode" not in st.session_state:
    st.session_state.analysis_mode = None   # "basic" or "deep"

if "deep_summary" not in st.session_state:
    st.session_state.deep_summary = None

if "deep_answer" not in st.session_state:
    st.session_state.deep_answer = None

# ---------------- SEARCH ----------------
query = st.text_input(
    "Enter a research topic",
    placeholder="e.g., transformers for NLP"
)

if query:
    results = semantic_search(query, top_k=5)

    st.subheader("📄 Top Results")

    for idx, row in results.iterrows():
        with st.expander(row["title"]):
            st.write(row["abstract"])

            # ---- View full paper ----
            if row.get("pdf_url"):
                st.markdown(f"[📄 View Full Paper (PDF)]({row['pdf_url']})")

            col1, col2 = st.columns(2)

            with col1:
                if st.button("🔍 Basic Analysis", key=f"basic_{idx}"):
                    st.session_state.selected_paper = row
                    st.session_state.analysis_mode = "basic"
                    st.session_state.deep_summary = None
                    st.session_state.deep_answer = None

            with col2:
                if st.button("🧠 Deep Analysis (Full Paper)", key=f"deep_{idx}"):
                    st.session_state.selected_paper = row
                    st.session_state.analysis_mode = "deep"
                    st.session_state.deep_summary = None
                    st.session_state.deep_answer = None

# ---------------- BASIC ANALYSIS ----------------
if st.session_state.analysis_mode == "basic" and st.session_state.selected_paper is not None:
    paper = st.session_state.selected_paper

    st.divider()
    st.header("📊 Basic Analysis (Abstract-Based)")

    st.subheader("📄 Abstract")
    st.write(paper["abstract"])

    st.subheader("✂️ Summary")
    st.write(summarize_text(paper["abstract"]))

    st.subheader("❓ Guided Questions")

    guided_questions = [
        "What is the main objective of this paper?",
        "What methodology is used?",
        "What are the limitations?"
    ]

    for q in guided_questions:
        st.write(f"**Q:** {q}")
        st.write(f"**A:** {answer_question(paper['abstract'], q)}")

# ---------------- DEEP ANALYSIS ----------------
if st.session_state.analysis_mode == "deep" and st.session_state.selected_paper is not None:
    paper = st.session_state.selected_paper

    st.divider()
    st.header("🧠 Deep Analysis (Full Paper)")

    # -------- Structured Summary --------
    if st.session_state.deep_summary is None:
        with st.spinner("Running deep analysis on full paper..."):
            summary, _, _ = run_deep_analysis(paper["pdf_url"])
            st.session_state.deep_summary = summary

    st.subheader("📘 Structured Summary")
    for section, content in st.session_state.deep_summary.items():
        st.markdown(f"### {section}")
        st.write(content)

    # -------- Custom Q&A --------
    st.subheader("💬 Ask a Question (Based on Full Paper)")

    user_question = st.text_input(
        "Ask any question strictly related to this paper",
        placeholder="e.g., What dataset is used for evaluation?"
    )

    if st.button("Get Answer"):
        if not user_question.strip():
            st.warning("Please enter a question.")
        else:
            with st.spinner("Searching the paper..."):
                _, answer, related = run_deep_analysis(
                    paper["pdf_url"],
                    question=user_question
                )
                st.session_state.deep_answer = (answer, related)

    if st.session_state.deep_answer:
        answer, related_questions = st.session_state.deep_answer

        st.success("Answer")
        st.write(answer)

        if related_questions:
            st.markdown("#### 🔁 Related Questions")
            for rq in related_questions:
                st.write(f"- {rq}")
