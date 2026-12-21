"""Task 1: chunk coaching_prospectus.txt, embed the chunks and store them in ChromaDB.

Run: python ingest.py
"""
import shutil

from langchain_chroma import Chroma

from rag_core import CHROMA_DIR, COLLECTION, chunk_id, chunk_prospectus, get_embeddings


def main():
    chunks = chunk_prospectus()
    shutil.rmtree(CHROMA_DIR, ignore_errors=True)  # fresh store, so re-running never duplicates chunks
    Chroma.from_texts(
        texts=chunks,
        embedding=get_embeddings(),
        metadatas=[{"chunk_id": chunk_id(i)} for i in range(len(chunks))],
        ids=[chunk_id(i) for i in range(len(chunks))],
        collection_name=COLLECTION,
        persist_directory=CHROMA_DIR,
    )
    print(f"Stored {len(chunks)} chunks in collection '{COLLECTION}' inside '{CHROMA_DIR}/'")


if __name__ == "__main__":
    main()
