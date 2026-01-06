import streamlit as st

st.markdown(
    """
    <style>
    /* Main background */
    .stApp {
        background: linear-gradient(
            135deg,
            #f6f1eb 0%,
            #efe5d8 50%,
            #e9dfd1 100%
        );
        color: #2b2b2b;
    }

    /* Remove default Streamlit padding look */
    .block-container {
        padding-top: 2rem;
    }

    /* Headers */
    h1, h2, h3, h4 {
        color: #2b2b2b;
        font-weight: 600;
    }

    /* Text */
    p, div {
        color: #2b2b2b;
    }

    /* Cards / expanders */
    .stExpander {
        background-color: #ffffff;
        border-radius: 8px;
        padding: 0.5rem;
        box-shadow: 0 2px 6px rgba(0,0,0,0.05);
    }

    /* Buttons */
    button[kind="primary"] {
        background-color: #d8cfc4;
        color: #2b2b2b;
        border-radius: 6px;
        border: none;
    }

    button[kind="secondary"] {
        background-color: #ece3d6;
        color: #2b2b2b;
        border-radius: 6px;
    }

    /* Input boxes */
    input, textarea {
        background-color: #ffffff !important;
        color: #2b2b2b !important;
        border-radius: 6px;
    }
    </style>
    """,
    unsafe_allow_html=True
)


st.set_page_config(
    page_title="AI Research Companion",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title(" AI Research Companion")
st.caption("AI-powered literature review and knowledge discovery")

st.write("Use the sidebar to navigate through the application.")
