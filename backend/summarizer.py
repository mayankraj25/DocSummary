# summarizer.py

import json
import re
from typing import Dict, List, Any
from langchain.chains.summarize import load_summarize_chain
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from .formatter import render_formatted
from .text_utils import make_text_splitter
from .prompts import MAP_PROMPT, REDUCE_PROMPT, EXTRACTION_PROMPT, SYSTEM_BASE, QA_PROMPT
from .domain_templates import SCHEMAS
from models.llm import get_llm

def _parse_minified_json(text: str) -> Dict[str, str]:
    """
    Extract a JSON object from a model response robustly.
    """
    try:
        m = re.search(r"\{.*\}", text, flags=re.S)
        if m:
            return json.loads(m.group(0))
        return json.loads(text)
    except Exception:
        return {
            "overview": text.strip(),
            "key_points": "Could not extract structured data. Raw summary provided above.",
            "conclusion": "Not available",
        }

def summarize_documents(
    docs: List[Document],
    domain: str,
    model: str | None = None,
    temperature: float | None = None,
) -> str:
    """
    Map–Reduce summarization, domain-field extraction, and formatted markdown.
    """
    llm = get_llm(model=model, temperature=temperature)

    # 1) Split documents into chunks
    splitter = make_text_splitter()
    split_docs = splitter.split_documents(docs)

    # 2) Use the standard "map_reduce" chain. This is the most reliable fix.
    summarize_chain = load_summarize_chain(
        llm,
        chain_type="map_reduce",
        map_prompt=MAP_PROMPT,
        combine_prompt=REDUCE_PROMPT,
        verbose=False,
    )

    # 3) Invoke the chain.
    reduced = summarize_chain.invoke({"input_documents": split_docs, "domain": domain})

    if isinstance(reduced, dict) and "output_text" in reduced:
        combined_bullets = reduced["output_text"].strip()
    else:
        combined_bullets = str(reduced).strip()

    # 4) Domain JSON extraction
    schema_instructions = SCHEMAS.get(domain.lower(), SCHEMAS["general"])

    extractor = (
        PromptTemplate.from_template(EXTRACTION_PROMPT.template)
        .partial(system=SYSTEM_BASE)
        | llm
        | StrOutputParser()
    )

    json_text = extractor.invoke({
        "combined": combined_bullets,
        "schema_instructions": schema_instructions,
        "domain": domain,
    })
    data = _parse_minified_json(json_text)

    # 5) Render final formatted markdown
    return render_formatted(domain, data)

def summarize_text(
    raw_text: str,
    domain: str,
    model: str | None = None,
    temperature: float | None = None,
) -> str:
    doc = Document(page_content=raw_text)
    return summarize_documents([doc], domain, model=model, temperature=temperature)

# --- NEW Q&A FUNCTIONALITY ---

def create_retriever(docs: List[Document], model: str | None = "text-embedding-3-small") -> Any:
    """
    Creates a FAISS vector store and retriever from document chunks.
    """
    splitter = make_text_splitter()
    split_docs = splitter.split_documents(docs)
    
    embeddings = OpenAIEmbeddings(model=model)
    vectorstore = FAISS.from_documents(split_docs, embeddings)
    
    return vectorstore.as_retriever()

def answer_query(retriever: Any, query: str, model: str | None = None, temperature: float | None = None) -> str:
    """
    Answers a query using the document retriever.
    """
    llm = get_llm(model=model, temperature=temperature)
    
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        chain_type_kwargs={"prompt": QA_PROMPT},
        return_source_documents=False, # Set to True if you want to see the source chunks
    )
    
    result = qa_chain.invoke({"query": query})
    return result.get("result", "Sorry, I could not find an answer.")