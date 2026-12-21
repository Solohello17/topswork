# LangChain for GenAI Applications

Module assignment (due Dec 22, 2026): five sessions, one folder each. Model: Gemini API (free tier). Everything is plain Python files and notebooks that read the key from an environment variable.

## Sessions

| # | Topic | Folder | Code | Outputs to generate with your key |
|---|---|---|---|---|
| 1 | Introduction to LangChain - Why & What | [`session_1_kirana/`](session_1_kirana) | written | `direct_outputs.txt`, `chain_outputs.txt`, `kirana_labels.csv` |
| 2 | Agents, Tools & Memory | [`session_2_society/`](session_2_society) | written | `agent_trace.csv`, `agent_memory_chat.txt` |
| 3 | Build Simple Chatbot | [`session_3_helpdesk/`](session_3_helpdesk) | written | `helpdesk_first_run.txt`, `helpdesk_v1_log.csv`, `helpdesk_v2_log.csv` (mark Y/N by hand), `helpdesk_edge_tests.txt` |
| 4 | Memory + Custom Tool Integration | [`session_4_fee_tool/`](session_4_fee_tool) | written, fee tests pass | `memory_chat.txt`, `memory_comparison.csv`, `tool_chat_log.csv` |
| 5 | Vector DB, RAG Intro & Streamlit Chatbot | [`session_5_rag_app/`](session_5_rag_app) | written | `chroma_store/`, `retrieval_check.csv`, `rag_answers.csv`, `helpdesk_app.png` |

Already generated and committed (no API needed): `session_1_kirana/prompt_preview.txt`, `session_2_society/tool_tests.txt`.

## Setup

```bash
pip install -r requirements.txt
export GEMINI_API_KEY="your-key"       # never put the key in a file
```

Optional: `GEMINI_MODEL` (default `gemini-2.5-flash`) and `GEMINI_EMBEDDING_MODEL` (default `gemini-embedding-001`). If a library warns that the default model ignores `temperature`, set `GEMINI_MODEL` to another Gemini model you can use.

Each session folder has its own README with the task list and the exact commands. Run them from inside that folder, because the scripts read and write files in the current directory.

## Before you submit

1. Generate the outputs listed above (and hand-mark `answered_from_facts` in the Session 3 logs).
2. In each notebook use Restart & Run All, then save.
3. Commit the session folders to `langchain_genai_projects` (folder names: `session_1_kirana`, `session_2_society`, `session_3_helpdesk`, `session_4_fee_tool`, `session_5_rag_app`) and submit each repository URL.
4. Check `git diff --cached` for secrets first. `.gitignore` already excludes `.env` and key files.
