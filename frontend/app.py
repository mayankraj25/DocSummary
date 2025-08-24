import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import streamlit as st
from dotenv import load_dotenv

from backend.pdf_reader import load_pdf_as_docs
from backend.summarizer import summarize_documents, summarize_text

load_dotenv()

st.set_page_config(page_title="DocuMind Summarizer", layout="wide")
st.title("📄 DocuMind —  Summarizer")

with st.sidebar:
    st.subheader("Settings")
    domain = st.selectbox("Select domain", ["General", "Legal", "Medical", "Technical"], index=0)
    temperature = st.slider("Temperature", 0.0, 1.0, 0.2, 0.1)
    mode = st.radio("Input mode", ["PDF Upload", "Paste Text"], index=0)
    st.caption("Tip: 'Paste Text' is great for quick testing. Use PDF upload for full docs.")

if mode == "PDF Upload":
    uploaded = st.file_uploader("Upload a PDF", type=["pdf"])
    if uploaded is not None:
        with st.spinner("Loading PDF..."):
            docs = load_pdf_as_docs(uploaded)
        st.success(f"Loaded {len(docs)} pages.")
        if st.button("Generate Summary"):
            with st.spinner("Summarizing Document..."):
                summary_md = summarize_documents(docs, domain, model="gpt-4o-mini", temperature=temperature)
            st.success("Summary ready ✅")
            st.markdown(summary_md)
            st.download_button(
                "⬇️ Download Summary (.md)",
                data=summary_md.encode("utf-8"),
                file_name="summary.md",
                mime="text/markdown",
            )
else:
    text = st.text_area("Paste text here", height=250)
    if st.button("Generate Summary"):
        if not text.strip():
            st.error("Please paste some text.")
        else:
            with st.spinner("Summarizing Document..."):
                summary_md = summarize_text(text, domain, model="gpt-4o-mini", temperature=temperature)
            st.success("Summary ready ✅")
            st.markdown(summary_md)
            st.download_button(
                "⬇️ Download Summary (.md)",
                data=summary_md.encode("utf-8"),
                file_name="summary.md",
                mime="text/markdown",
            )