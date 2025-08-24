# prompts.py

from langchain_core.prompts import PromptTemplate

SYSTEM_BASE = (
    "You are an expert document analyst and summarizer. "
    "Be concise, faithful to the source, and readable. Use '-' for bullets. "
    "Avoid hallucinations; if information is unknown, write 'Not available'."
)

MAP_PROMPT = PromptTemplate(
    input_variables=["text", "domain"],
    template=(
        f"{SYSTEM_BASE}\n\n"
        "Your task is to summarize a chunk from a {domain} document.\n\n"
        "--- DOCUMENT CHUNK ---\n"
        "{text}\n"
        "--- END CHUNK ---\n\n"
        "Provide a concise, bulleted summary of the key points, facts, or steps described in the chunk."
    ),
)

REDUCE_PROMPT = PromptTemplate(
    input_variables=["text"],
    template=(
        f"{SYSTEM_BASE}\n\n"
        "Merge these partial summaries into a single concise bullet list:\n\n"
        "{text}\n\n"
        "Instructions:\n"
        "- Merge overlaps and structure the information logically.\n"
        "- Keep 8–12 bullets.\n"
        "- Use a neutral, factual tone."
    ),
)

EXTRACTION_PROMPT = PromptTemplate(
    input_variables=["combined", "schema_instructions", "domain"],
    template=(
        f"{SYSTEM_BASE}\n\n"
        "Act as a {domain} information extractor.\n"
        "{schema_instructions}\n\n"
        "Combined bullets:\n{combined}\n\n"
        "Return strictly valid, minified JSON only."
    ),
)