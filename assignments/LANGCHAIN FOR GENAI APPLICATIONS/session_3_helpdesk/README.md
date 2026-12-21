# Session 3 - Build Simple Chatbot

Command-line helpdesk bot for the fictional **BrightPath Coaching Academy** (3 courses with `fee_inr`, 3 batch timings in a Python dictionary, sent as facts with every question).

## Tasks and where they live
- **Task 2** - `helpdesk_bot.py`: `input()` loop, LangChain chain, temperature 0, stops on `exit`. 3-question session saved to `helpdesk_first_run.txt`.
- **Task 3** - same file: chat prompt template (system message with class name, facts and the rule "Answer only from the facts, otherwise say: Please call the office", repeated at the end; human message for the question). 10 fixed questions (6 answerable, 4 not) saved to `helpdesk_v1_log.csv`. You mark `answered_from_facts` as Y or N by hand.
- **Task 1** - `SYSTEM_V2` in `helpdesk_bot.py`: under 40 words, one polite closing line, fees in Rs. Facts dictionary unchanged. Same 10 questions into `helpdesk_v2_log.csv`, then `compare_versions.py` prints the v1 vs v2 table.
- **Task 4** - `ask()` in `helpdesk_bot.py`: handles empty input, over 300 characters and model errors with `try`/`except`; prints `Bot: <answer> (x.x s)` using `time.perf_counter()`. 5 edge cases saved to `helpdesk_edge_tests.txt`.

## Run order (with your key)
```bash
export GEMINI_API_KEY="your-key"
python run_experiments.py first_run   # helpdesk_first_run.txt
python run_experiments.py v1          # helpdesk_v1_log.csv  -> mark Y/N by hand
python run_experiments.py v2          # helpdesk_v2_log.csv  -> mark Y/N by hand
python compare_versions.py            # v1 vs v2 table
python run_experiments.py edge        # helpdesk_edge_tests.txt
python helpdesk_bot.py                # chat yourself
```

## Files
- [x] `helpdesk_bot.py`, `run_experiments.py`, `compare_versions.py`
- [ ] `helpdesk_first_run.txt`, `helpdesk_v1_log.csv`, `helpdesk_v2_log.csv`, `helpdesk_edge_tests.txt` (generate with your key)

Never commit the API key.
