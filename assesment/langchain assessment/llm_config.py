"""LLM settings shared by all tasks.

Any OpenAI-compatible endpoint works. Put the values in a .env file next to
this file (see .env.example). Without a .env, a local Ollama server is used.
"""
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv(Path(__file__).with_name(".env"))

GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"


def settings():
    gemini_key = os.getenv("GEMINI_API_KEY")
    if gemini_key:
        base_url, api_key, model = GEMINI_URL, gemini_key, "gemini-3.5-flash-lite"
    else:
        base_url, api_key, model = "http://localhost:11434/v1", "ollama", "llama3.2"
    return (
        os.getenv("LLM_BASE_URL", base_url),
        os.getenv("LLM_API_KEY", api_key),
        os.getenv("LLM_MODEL", model),
    )


def get_llm(temperature=0.3):
    base_url, api_key, model = settings()
    return ChatOpenAI(base_url=base_url, api_key=api_key, model=model,
                      temperature=temperature, timeout=60, max_retries=2)


def get_agent_llm(temperature=0.3):
    """Model for tool-calling agents.

    Gemini needs its own LangChain class here: its tool calls carry a
    "thought signature" that the OpenAI-compatible route drops.
    """
    base_url, api_key, model = settings()
    if base_url != GEMINI_URL:
        return get_llm(temperature)
    from langchain_google_genai import ChatGoogleGenerativeAI
    return ChatGoogleGenerativeAI(model=model, api_key=api_key,
                                  temperature=temperature, timeout=60)
