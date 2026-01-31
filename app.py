import streamlit as st
import pdfplumber
from main import summarize_text
st.set_page_config(page_title="AI PDF Summarizer", layout="centered")
st.title("AI PDF Summarizer")
uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])
if uploaded_file:
    with pdfplumber.open(uploaded_file) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text() or ""
    if st.button("Summarize"):
        with st.spinner("Summarizing..."):
            summary = summarize_text(text)
        st.subheader("Summary")
        st.write(summary)
