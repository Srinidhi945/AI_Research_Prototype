import streamlit as st
import pandas as pd

st.title("📊 Dashboard")

df = pd.read_csv("data/papers.csv")

st.subheader("🔥 Top 5 Recent Papers")

recent = df.sort_values("published", ascending=False).head(5)

for _, row in recent.iterrows():
    st.write("- ", row["title"])
