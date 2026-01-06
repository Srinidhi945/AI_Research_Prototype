import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Research Companion",
    layout="wide"
)

# ---------------- GLOBAL STYLES ----------------
st.markdown("""
<style>

/* ---------- GLOBAL BACKGROUND ---------- */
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

[data-testid="stAppViewContainer"] {
    background: transparent;
}

/* ---------- HIDE STREAMLIT UI ---------- */
[data-testid="stSidebar"] {display: none;}
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

/* ---------- TYPOGRAPHY ---------- */
.stMarkdown h1 {
    color: #1c1c1c !important;   /* near-black */
    font-weight: 800;
}

.stMarkdown h2,
.stMarkdown h3 {
    color: #243447 !important;   /* dark blue-gray */
    font-weight: 700;
}

.stMarkdown p {
    color: #2b2b2b;
    font-size: 16px;
    line-height: 1.6;
}

/* ---------- BUTTON STYLING ---------- */
.stButton > button {
    background-color: #1f2933;   /* dark slate */
    color: #ffffff;              /* visible text */
    border-radius: 10px;
    padding: 12px 20px;
    font-size: 15px;
    font-weight: 600;
    border: none;
    transition: all 0.2s ease-in-out;
}

/* Hover state */
.stButton > button:hover {
    background-color: #243447;   /* dark blue */
    color: #ffffff;
    transform: translateY(-1px);
}

/* Focus / active */
.stButton > button:focus {
    outline: none;
    box-shadow: 0 0 0 2px rgba(36, 52, 71, 0.35);
}

</style>
""", unsafe_allow_html=True)

# ---------------- HOME CONTENT ----------------
st.markdown(
    """
    <h1 style="
        text-align: center;
        color: #1c1c1c;
        text-shadow: 0px 1px 1px rgba(0,0,0,0.08);
    ">
        AI-Powered Scientific Research Companion
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style="
        text-align: center;
        color: #2b2b2b;
        font-size: 17px;
        max-width: 900px;
        margin: auto;
    ">
    A unified platform for discovering, analyzing, and understanding scientific
    literature using artificial intelligence.
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

st.markdown("### Welcome")

st.write(
    "This application assists researchers and students in efficiently navigating "
    "scientific literature. It provides semantic search, structured summarization, "
    "and intelligent question-answering capabilities to support literature review "
    "and knowledge discovery."
)

st.divider()

# ---------------- NAVIGATION BUTTONS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Dashboard", use_container_width=True):
        st.switch_page("pages/2_dashboard.py")

with col2:
    if st.button("Search Papers", use_container_width=True):
        st.switch_page("pages/3_search_papers.py")

with col3:
    if st.button("Upload PDF", use_container_width=True):
        st.switch_page("pages/4_upload_pdf.py")
