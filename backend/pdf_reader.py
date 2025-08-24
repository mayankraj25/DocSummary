from langchain_community.document_loaders import PyPDFium2Loader
from .text_utils import save_temp_pdf

def load_pdf_as_docs(uploaded_file):
    """
    Convert a Streamlit UploadedFile to a temp path and load as LangChain Documents.
    """
    temp_path = save_temp_pdf(uploaded_file)
    loader = PyPDFium2Loader(temp_path)
    docs = loader.load()
    return docs