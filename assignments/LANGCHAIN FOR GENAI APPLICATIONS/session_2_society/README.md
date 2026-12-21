# Session 2 - Agents, Tools & Memory

Fictional housing society: **Green Meadows Residency**.

## Tasks
1. `society_agent.ipynb`: agent with both tools (Gemini). 6 questions (3 calculator, 2 rule, 1 no tool), saved to `agent_trace.csv`; prints how many of 6 chose the right tool.
2. Same notebook: add conversation memory, run a 4-turn chat, save to `agent_memory_chat.txt`, print True/False for "last answer contains 60000". No vector DB or Streamlit.
3. `society_tools.py`: `calculator` (add/multiply) and `rule_lookup` (dictionary of 8 rules, keyword search) tools. Tested directly with 3 inputs each, results in `tool_tests.txt`. No `eval()`.

## Files
- [x] `society_tools.py`
- [x] `tool_tests.txt` (generated)
- [x] `society_agent.ipynb` (cells written)
- [ ] `agent_trace.csv` (run notebook with your key)
- [ ] `agent_memory_chat.txt` (run notebook with your key)

Run: `export GEMINI_API_KEY=...`, then Restart & Run All in `society_agent.ipynb`.
