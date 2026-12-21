# Session 5 - Vector DB, RAG Intro & Streamlit Chatbot

BrightPath Coaching Academy (fictional). RAG helpdesk over `coaching_prospectus.txt`.

## Tasks and where they live
1. **Prospectus + ChromaDB** - `coaching_prospectus.txt` (769 words; every fee, timing and refund rule is an invented number). `ingest.py` splits it into ~300 character chunks with 50 characters of overlap (27 chunks), embeds them with Gemini embeddings and stores them in the persistent collection `prospectus_chunks` inside `chroma_store/`. Prints the chunk count. `rag_core.py` uses the same embedding model for storing and for searching.
2. **Retrieval check** - `retrieval_check.py` asks 8 questions (`questions.py`), each answerable from one paragraph, fetches the top 3 chunks and saves `retrieval_check.csv` (question, top_chunk_ids, expected_chunk_id, hit_in_top3). Prints hits out of 8 and, for each miss, the question and returned distances. Chunk size is not tuned to raise the score: report what you get.
3. **RAG chain** - `rag_helpdesk.ipynb`: top 3 chunks are the only context for the model (temperature 0), rule "If the context lacks the answer, say: Please call the office". Runs the 8 questions plus 2 not covered by the prospectus, saves `rag_answers.csv`, and prints the retrieved text for one question.
4. **Streamlit app** - `helpdesk_app.py`: chat messages, retrieved chunks in an expander, history in `st.session_state`, ChromaDB loaded once with `st.cache_resource`. Local only, no deployment.

## Run order (with your key)
```bash
pip install langchain langchain-google-genai langchain-chroma langchain-text-splitters chromadb streamlit
export GEMINI_API_KEY="your-key"
python ingest.py
python retrieval_check.py
jupyter notebook rag_helpdesk.ipynb      # Restart & Run All
streamlit run helpdesk_app.py            # ask 5 questions, save a screenshot as helpdesk_app.png
```

## Files
- [x] `coaching_prospectus.txt`, `rag_core.py`, `questions.py`, `ingest.py`, `retrieval_check.py`, `rag_helpdesk.ipynb`, `helpdesk_app.py`
- [ ] `chroma_store/`, `retrieval_check.csv`, `rag_answers.csv`, `helpdesk_app.png` (generate with your key)

Never commit the API key.
