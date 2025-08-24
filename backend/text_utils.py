import os
import tempfile
from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter

def save_temp_pdf(uploaded_file) -> str:
    """
    Persist the uploaded PDF to a temp file and return its path.
    """
    fd, temp_path = tempfile.mkstemp(suffix=".pdf")
    with os.fdopen(fd, "wb") as tmp:
        tmp.write(uploaded_file.read())
    return temp_path

def make_text_splitter(chunk_size: int = 4000, chunk_overlap: int = 400):
    """
    Recursive splitter that respects paragraphs/sentences where possible.
    """
    return RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""],
    )

def docs_to_page_content(docs: List) -> List[str]:
    """
    Extract plain strings from LangChain Documents.
    """
    return [d.page_content for d in docs if getattr(d, "page_content", None)]