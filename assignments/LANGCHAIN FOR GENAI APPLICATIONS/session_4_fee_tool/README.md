# Session 4 - Memory + Custom Tool Integration

BrightPath Coaching Academy (fictional). Builds on the Session 3 helpdesk bot. Courses now carry a **monthly** `fee_inr`: Maths Foundation Rs 2000, Science Booster Rs 2500, English Speaking Basics Rs 1250.

## Tasks and where they live
1. **Memory (last 6 messages)** - `HelpdeskBot(memory_type="window")` in `helpdesk_bot.py`. 4-turn chat (turn 3 "What about the evening batch?", turn 4 "And its fee?") saved to `memory_chat.txt`.
2. **Memory comparison** - same class, `memory_type="window"` vs `"full"`. One scripted 12-turn list (turn 1 "My child is in class 9", turn 12 "Which class is my child in?") run for both, saved to `memory_comparison.csv` (memory_type, recalled_class, messages_sent_turn_12). Messages sent = conversation history + the new question; the system message is not counted. `recalled_class` is detected automatically (reply contains "9" or "nine"); read the turn 12 replies it prints to double-check.
3. **`fee_tool.py`** - `calculate_fee(course, months, siblings_enrolled)`: monthly fee x months, 10% off if siblings_enrolled >= 1, a further 5% if months >= 3 (the discounts add up to 15% and apply once), rounded half-up to a whole rupee. Plain Python, no LLM arithmetic. **`test_fee_tool.py`** has 5 asserts with exact totals (run `python test_fee_tool.py`: all pass).
4. **Fee tool in the chatbot** - `fee_calculator` is registered as a LangChain tool and bound to the model. 6 questions (3 fee calculations, 3 general) saved to `tool_chat_log.csv` (question, tool_called Y/N, answer); the script checks the 3 fee totals against `calculate_fee`.

## Run order (with your key)
```bash
python test_fee_tool.py
export GEMINI_API_KEY="your-key"
python run_experiments.py memory_chat   # memory_chat.txt
python run_experiments.py compare       # memory_comparison.csv
python run_experiments.py tool_chat     # tool_chat_log.csv
python helpdesk_bot.py                  # chat yourself
```

## Files
- [x] `helpdesk_bot.py`, `fee_tool.py`, `test_fee_tool.py`, `run_experiments.py`
- [ ] `memory_chat.txt`, `memory_comparison.csv`, `tool_chat_log.csv` (generate with your key)

No vector database or Streamlit. Never commit the API key.
