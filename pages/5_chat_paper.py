import streamlit as st
import sys
import os

# ---------------- PATH FIX ----------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from scripts.deep_analysis import run_deep_analysis

# ---------------- PAGE CONFIG ----------------
st.set_page_config(layout="wide")

# ---------------- GLOBAL STYLES ----------------
st.markdown("""
<style>
/* ---------- BACKGROUND ---------- */
.stApp {
    background: linear-gradient(
        135deg,
        #d9f1f1 0%,
        #e6e4f6 30%,
        #f6e1eb 55%,
        #fdf1dc 80%
    );
}

/* ---------- HIDE STREAMLIT UI ---------- */
[data-testid="stSidebar"] { display:none; }
#MainMenu, footer { visibility:hidden; }

/* ---------- HEADINGS ---------- */
.stMarkdown h1 {
    color: #1c1c1c;
    font-weight: 800;
}

/* ---------- CHAT TEXT ---------- */
.stMarkdown p {
    color: #2b2b2b;
    font-size: 16px;
}

/* ---------- LABELS (FIXED HERE) ---------- */
label {
    color: #5a5a5a !important;   /* medium grey */
    font-weight: 600;
}

/* ---------- TEXT INPUT ---------- */
.stTextInput input {
    color: #1f2933;              /* dark text inside box */
    background-color: #ffffff;
}

/* Placeholder text */
.stTextInput input::placeholder {
    color: #8a8a8a !important;   /* light grey */
}

/* ---------- INFO / HELP TEXT ---------- */
small, .stMarkdown span {
    color: #6f6f6f;
}

/* ---------- BUTTONS ---------- */
.stButton > button {
    background: #ffffff;
    color: #1f2933;
    border-radius: 10px;
    border: 1px solid #cfd6df;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "selected_paper" not in st.session_state:
    st.warning("No paper selected. Please search and select a paper first.")
    st.stop()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "current_input" not in st.session_state:
    st.session_state.current_input = ""

if "suggested_questions" not in st.session_state:
    st.session_state.suggested_questions = []

paper = st.session_state.selected_paper

# ---------------- HEADER ----------------
st.markdown("<h1>Paper Q&A</h1>", unsafe_allow_html=True)
st.markdown(f"**{paper['title']}**")
st.divider()

# ---------------- CHAT HISTORY ----------------
for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.markdown(f"**You:** {msg['content']}")
    else:
        st.markdown(f"**Assistant:** {msg['content']}")

st.markdown("---")

# ---------------- INPUT ----------------
st.session_state.current_input = st.text_input(
    "Ask a question about this paper",
    value=st.session_state.current_input,
    placeholder="e.g., What dataset was used?"
)

if st.button("Ask"):
    if st.session_state.current_input.strip():
        question = st.session_state.current_input

        st.session_state.chat_history.append(
            {"role": "user", "content": question}
        )

        with st.spinner("Searching the paper..."):
            _, answer, related = run_deep_analysis(
                paper["pdf_url"],
                question=question
            )

        st.session_state.chat_history.append(
            {"role": "assistant", "content": answer}
        )

        st.session_state.suggested_questions = related or []
        st.session_state.current_input = ""
        st.rerun()

# ---------------- FOLLOW-UPS ----------------
if st.session_state.suggested_questions:
    st.markdown("**Suggested Follow-up Questions:**")
    for i, q in enumerate(st.session_state.suggested_questions):
        if st.button(q, key=f"suggest_{i}"):
            st.session_state.current_input = q
            st.rerun()

# ---------------- BACK ----------------
st.divider()
if st.button("⬅ Back to Search"):
    st.switch_page("pages/3_search_papers.py")
