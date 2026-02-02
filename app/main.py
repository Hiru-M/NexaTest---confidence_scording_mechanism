import streamlit as st
from app.pipeline import run_pipeline
from database.models import fetch_recent_results

st.write("Streamlit loaded main.py")

st.title("LLM QA Confidence Scoring System")

question = st.text_input("Enter a question")

if st.button("Generate & Score") and question:
    result = run_pipeline(question)

    st.subheader("Answer")
    st.write(result["answer"])

    st.subheader("Confidence")
    st.metric(
        "Score",
        f"{result['final_score']:.2f}",
        result["band"]
    )

    st.subheader("Score Breakdown")
    st.json(result["scores"])

    if result["warnings"]:
        st.warning(" | ".join(result["warnings"]))

st.subheader("Recent History")
rows = fetch_recent_results()

for q, score, band, ts in rows:
    st.write(f"{ts} — {q} → {score:.2f} ({band})")
