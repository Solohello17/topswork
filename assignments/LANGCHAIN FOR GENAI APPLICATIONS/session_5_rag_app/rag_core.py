"""Shared pieces for Session 5: embeddings, the ChromaDB store, chunking and the RAG prompt.

Setup:
    pip install langchain langchain-google-genai langchain-chroma langchain-text-splitters chromadb streamlit
    export GEMINI_API_KEY="your-key"      # never type the key into any file
"""
import os

from langchain_text_splitters import RecursiveCharacterTextSplitter

PROSPECTUS_FILE = "coaching_prospectus.txt"
CHROMA_DIR = "chroma_store"
COLLECTION = "prospectus_chunks"
CHUNK_SIZE = 300
CHUNK_OVERLAP = 50
TOP_K = 3
FALLBACK = "Please call the office."

RAG_SYSTEM = (
    "You are the helpdesk assistant of BrightPath Coaching Academy. "
    "Use only the context below to answer. "
    f"If the context lacks the answer, say: {FALLBACK}\n\n"
    "Context:\n{context}"
)


def chunk_prospectus(path=PROSPECTUS_FILE):
    """Split the prospectus into ~300 character chunks with 50 characters of overlap."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    return splitter.split_text(text)


def chunk_id(i):
    return f"chunk_{i:03d}"


def get_embeddings():
    """One embedding model, used for both storing and searching."""
    from langchain_google_genai import GoogleGenerativeAIEmbeddings

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit("GEMINI_API_KEY is not set. Export it as an environment variable first.")
    return GoogleGenerativeAIEmbeddings(
        model=os.environ.get("GEMINI_EMBEDDING_MODEL", "gemini-embedding-001"),
        google_api_key=api_key,
    )


def get_store(embeddings=None):
    """Open the persistent ChromaDB collection (created by ingest.py)."""
    from langchain_chroma import Chroma

    return Chroma(
        collection_name=COLLECTION,
        embedding_function=embeddings or get_embeddings(),
        persist_directory=CHROMA_DIR,
    )


def get_chat_model():
    from langchain_google_genai import ChatGoogleGenerativeAI

    return ChatGoogleGenerativeAI(
        model=os.environ.get("GEMINI_MODEL", "gemini-2.5-flash"),
        temperature=0,
        google_api_key=os.environ.get("GEMINI_API_KEY"),
    )


def retrieve(store, question, k=TOP_K):
    """Top-k chunks as (chunk_id, text) pairs."""
    docs = store.similarity_search(question, k=k)
    return [(d.metadata["chunk_id"], d.page_content) for d in docs]


def format_context(chunks):
    return "\n\n".join(f"[{cid}] {text}" for cid, text in chunks)
