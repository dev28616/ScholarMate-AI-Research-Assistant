import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


from agents.summarizer import generate_summary
from agents.qa_generator import generate_qa
from agents.quiz_generator import generate_quiz
from utils.pdf_parser import extract_text_from_pdf

import streamlit as st


st.title("ScholarMate: AI Research Assistant")

uploaded_file = st.file_uploader("Upload a Research Paper (PDF)", type=["pdf"])

if uploaded_file:
    raw_text = extract_text_from_pdf(uploaded_file)
    st.success("PDF successfully processed!")

    with st.expander("Generate Summary"):
        if st.button("Summarize"):
            summary = generate_summary(raw_text)
            st.markdown("### Summary")
            st.write(summary)

    with st.expander("Generate Q&A"):
        if st.button("Generate Questions"):
            questions = generate_qa(raw_text)
            for q, a in questions:
                st.write(f"**Q:** {q}")
                st.write(f"**A:** {a}")
                st.markdown("---")

    with st.expander("Generate Quiz"):
        if st.button("Create Quiz"):
            quiz = generate_quiz(raw_text)
            for item in quiz:
                st.write(f"**Q:** {item['question']}")
                for option in item['options']:
                    st.write(f"- {option}")
                st.markdown("---")