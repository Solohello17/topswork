"""Task 2: query the collection with 8 questions, fetch the top 3 chunks each, save retrieval_check.csv.

Run: python retrieval_check.py
Chunk size is NOT tuned to chase a higher hit count; whatever it scores is what gets reported.
"""
import csv

from questions import QUESTIONS
from rag_core import chunk_id, chunk_prospectus, get_store


def expected_chunk_id(chunks, snippet):
    hits = [i for i, c in enumerate(chunks) if snippet in c]
    assert len(hits) == 1, f"snippet must be in exactly one chunk, found {len(hits)}: {snippet!r}"
    return chunk_id(hits[0])


def main():
    chunks = chunk_prospectus()
    store = get_store()
    rows, hits, misses = [], 0, []
    for question, snippet in QUESTIONS:
        expected = expected_chunk_id(chunks, snippet)
        results = store.similarity_search_with_score(question, k=3)  # (document, distance)
        top_ids = [doc.metadata["chunk_id"] for doc, _ in results]
        hit = expected in top_ids
        hits += hit
        rows.append({
            "question": question,
            "top_chunk_ids": " ".join(top_ids),
            "expected_chunk_id": expected,
            "hit_in_top3": "Y" if hit else "N",
        })
        if not hit:
            misses.append((question, [(d.metadata["chunk_id"], round(float(s), 4)) for d, s in results]))

    with open("retrieval_check.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["question", "top_chunk_ids", "expected_chunk_id", "hit_in_top3"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Hits in top 3: {hits} out of {len(QUESTIONS)}")
    for question, dists in misses:
        print(f"MISS: {question}\n   returned (chunk_id, distance): {dists}")


if __name__ == "__main__":
    main()
