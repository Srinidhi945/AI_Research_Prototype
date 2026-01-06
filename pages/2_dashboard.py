import streamlit as st
import pandas as pd
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(layout="wide")

# ---------------- GLOBAL STYLES ----------------
st.markdown("""
<style>
/* Background gradient */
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

/* Hide sidebar */
[data-testid="stSidebar"] {display: none;}
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
            
/* ---------- PAGE HEADINGS ---------- */
.stMarkdown h1 {
    color: #1c1c1c !important;   /* near-black */
    font-weight: 800;
}

.stMarkdown h2,
.stMarkdown h3 {
    color: #243447 !important;   /* dark blue-gray */
    font-weight: 700;
}


/* Card styling */
.paper-card {
    padding: 18px;
    border-radius: 12px;
    background-color: rgba(246, 241, 231, 0.94);
    margin-bottom: 18px;
    border: 1px solid #e3dccf;
}

.paper-title {
    font-size: 19px;
    font-weight: 700;
    color: #1f1f1f;
    margin-bottom: 6px;
}

.paper-meta {
    font-size: 13px;
    color: #6b6b6b;
    margin-bottom: 8px;
}

.paper-abstract {
    font-size: 14px;
    color: #333333;
    line-height: 1.5;
}

.paper-links a {
    text-decoration: none;
    margin-right: 14px;
    font-weight: 600;
    color: #2c6bed;
}
.paper-links a:hover {
    text-decoration: underline;
}
            
.stMarkdown p {
    color: #2b2b2b;
    font-size: 16px;
    line-height: 1.6;
}

</style>
""", unsafe_allow_html=True)

# ---------------- PAGE CONTENT ----------------
st.markdown("<h1>Research Dashboard</h1>", unsafe_allow_html=True)
st.write("Trending and recent research papers")

# ---------------- LOAD DATA ----------------
DATA_PATH = "data/papers.csv"

if not os.path.exists(DATA_PATH):
    st.warning("No research papers found. Please run the paper fetching script.")
    st.stop()

df = pd.read_csv(DATA_PATH)

# Sort by date if available
if "published" in df.columns:
    df = df.sort_values(by="published", ascending=False)

df = df.head(10)

# ---------------- DISPLAY PAPERS ----------------
for _, row in df.iterrows():
    st.markdown(f"""
    <div class="paper-card">
        <div class="paper-title">{row['title']}</div>
        <div class="paper-meta">
            Published: {row['published']} | Category: {row['categories']}
        </div>
        <div class="paper-abstract">
            {row['abstract'][:320]}...
        </div>
        <div class="paper-links">
            <a href="{row['pdf_url']}" target="_blank">View Full Paper (PDF)</a>
        </div>
    </div>
    """, unsafe_allow_html=True)
