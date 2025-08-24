import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

def get_llm(model: str | None = None, temperature: float | None = None) -> ChatOpenAI:
    """
    Centralized OpenAI LLM factory for consistency across the app.
    """
    model_name = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    temp = float(temperature if temperature is not None else os.getenv("OPENAI_TEMPERATURE", 0.2))
    return ChatOpenAI(model=model_name, temperature=temp)