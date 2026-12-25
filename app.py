"""Streamlit web app: streamlit run app.py"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

import streamlit as st
from pypdf import PdfReader

from pdf_chatbot.core import PdfChatbot

st.title("📄 AI PDF Chatbot")
st.write("Upload a PDF and ask questions about its content.")

uploaded = st.file_uploader("Choose a PDF", type="pdf")
if uploaded:
    reader = PdfReader(uploaded)
    text = "\n\n".join((page.extract_text() or "") for page in reader.pages)
    if text.strip():
        chatbot = PdfChatbot(text)
        question = st.text_input("Ask a question about this PDF")
        if question:
            answers = chatbot.ask(question)
            if not answers:
                st.warning("I could not find that in the document.")
            for answer in answers:
                st.markdown(f"**{answer.score:.0%} match**")
                st.write(answer.passage)
    else:
        st.error("No readable text found. The PDF may be scanned images.")
