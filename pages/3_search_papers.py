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

# ---------------- PAGE CONFIG ----------------
st.set_page_config(layout="wide")

# ---------------- GLOBAL STYLES ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #d9f1f1 0%,
        #e6e4f6 30%,
        #f6e1eb 55%,
        #fdf1dc 80%
    );
    background-attachment: fixed;
}
[data-testid="stAppViewContainer"] { background: transparent; }
[data-testid="stSidebar"] { display: none; }
#MainMenu, footer { visibility: hidden; }

.stMarkdown h1 { color:#1c1c1c; font-weight:800; }
.stMarkdown h2, .stMarkdown h3 { color:#243447; font-weight:700; }
.stMarkdown p, div { color:#2b2b2b; font-size:16px; }

.stButton > button {
    background:#ffffff;
    color:#1f2933;
    border-radius:10px;
    border:1px solid #cfd6df;
    font-weight:600;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "search_results" not in st.session_state:
    st.session_state.search_results = None

if "selected_paper" not in st.session_state:
    st.session_state.selected_paper = None

if "full_summary" not in st.session_state:
    st.session_state.full_summary = None

# ---------------- TITLE ----------------
st.markdown("<h1>Search Research Papers</h1>", unsafe_allow_html=True)
st.write("Find, review, and analyze scientific papers using AI.")
st.divider()

# ---------------- SEARCH ----------------
query = st.text_input(
    "Enter a research topic",
    placeholder="e.g., transformers, federated learning"
)

if st.button("Search Papers"):
    if query.strip():
        with st.spinner("Searching papers..."):
            st.session_state.search_results = semantic_search(query, top_k=5)
            st.session_state.selected_paper = None
            st.session_state.full_summary = None
    else:
        st.warning("Please enter a topic.")

# ---------------- RESULTS ----------------
if st.session_state.search_results is not None:
    st.subheader("Search Results")

    for idx, row in st.session_state.search_results.iterrows():
        with st.expander(row["title"]):
            st.write(row["abstract"])

            if st.button("Select Paper", key=f"select_{idx}"):
                st.session_state.selected_paper = row
                st.session_state.full_summary = None

# ---------------- PAPER ACTIONS ----------------
if st.session_state.selected_paper is not None:
    paper = st.session_state.selected_paper

    st.divider()
    st.subheader("Selected Paper")
    st.markdown(f"**{paper['title']}**")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        basic_btn = st.button("Basic Info")

    with col2:
        summary_btn = st.button("Full Summary")

    with col3:
        if st.button("Ask Questions (Chat)"):
            st.switch_page("pages/5_chat_paper.py")

    with col4:
        st.markdown(
            f"""
            <a href="{paper['pdf_url']}" target="_blank">
            <button style="
                background:white;
                color:#1f2933;
                border:1px solid #cfd6df;
                border-radius:10px;
                padding:10px 20px;
                font-weight:600;">
                View Full PDF
            </button>
            </a>
            """,
            unsafe_allow_html=True
        )

    # ---------- BASIC INFO ----------
    if basic_btn:
        st.divider()
        st.markdown("### Abstract")
        st.write(paper["abstract"])

        st.markdown("### Abstract Summary")
        st.write(summarize_text(paper["abstract"]))

        st.markdown("### Guided Q&A")
        for q in [
            "What is the main objective of this paper?",
            "What methodology is used?",
            "What are the limitations?"
        ]:
            st.write(f"**Q:** {q}")
            st.write(f"**A:** {answer_question(paper['abstract'], q)}")

    # ---------- FULL SUMMARY ----------
    if summary_btn:
        st.divider()
        st.markdown("### Full Paper Summary")

        if st.session_state.full_summary is None:
            with st.spinner("Analyzing full paper..."):
                summary, _, _ = run_deep_analysis(paper["pdf_url"])
                st.session_state.full_summary = summary

        for section, content in st.session_state.full_summary.items():
            st.markdown(f"**{section}**")
            st.write(content)
