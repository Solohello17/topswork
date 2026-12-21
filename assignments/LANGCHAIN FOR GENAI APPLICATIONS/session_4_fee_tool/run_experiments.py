"""Runs the assignment's saved outputs. Usage: python run_experiments.py <memory_chat|compare|tool_chat>

    memory_chat -> memory_chat.txt         (Task 1: 4-turn chat with last-6-messages memory)
    compare     -> memory_comparison.csv   (Task 2: window vs full history, same 12 scripted turns)
    tool_chat   -> tool_chat_log.csv       (Task 4: 6 questions with the fee tool connected)
"""
import csv
import sys

from fee_tool import calculate_fee
from helpdesk_bot import HelpdeskBot, format_reply, make_model

MEMORY_CHAT = [
    "I am interested in the Maths Foundation course.",
    "What time is the morning batch?",
    "What about the evening batch?",
    "And its fee?",
]

# 12 messages, identical for both memory types. Turn 1 states the class, turn 12 asks for it.
SCRIPTED_12 = [
    "My child is in class 9.",
    "What time is the morning batch?",
    "What time is the afternoon batch?",
    "What time is the evening batch?",
    "What is the monthly fee for Maths Foundation?",
    "What is the monthly fee for Science Booster?",
    "What is the monthly fee for English Speaking Basics?",
    "Which course is the cheapest?",
    "Which course is the most expensive?",
    "Do you have a morning batch for Science Booster?",
    "How many courses do you offer?",
    "Which class is my child in?",
]

# (question, kind, course, months, siblings): kind "fee" must be answered by the tool
TOOL_QUESTIONS = [
    ("What is the total fee for Maths Foundation for 6 months if one sibling is already enrolled?", "fee", "Maths Foundation", 6, 1),
    ("How much will Science Booster cost for 3 months with no siblings enrolled?", "fee", "Science Booster", 3, 0),
    ("Total fee for English Speaking Basics for 2 months with 2 siblings enrolled?", "fee", "English Speaking Basics", 2, 2),
    ("What time is the afternoon batch?", "general", None, None, None),
    ("Which courses do you offer?", "general", None, None, None),
    ("Do you provide a hostel facility?", "general", None, None, None),
]


def memory_chat():
    bot = HelpdeskBot(make_model(), memory_type="window")
    with open("memory_chat.txt", "w", encoding="utf-8") as f:
        for q in MEMORY_CHAT:
            reply, seconds = bot.ask(q)
            block = f"You: {q}\n{format_reply(reply, seconds)}\n"
            print(block)
            f.write(block + "\n")


def compare():
    rows = []
    for memory_type in ("window", "full"):
        bot = HelpdeskBot(make_model(), memory_type=memory_type)
        for message in SCRIPTED_12:  # one list, so both runs get identical input
            reply, _ = bot.ask(message)
        recalled = "Y" if ("9" in reply or "nine" in reply.lower()) else "N"
        rows.append({
            "memory_type": "last_6_messages" if memory_type == "window" else "full_history",
            "recalled_class": recalled,
            "messages_sent_turn_12": bot.last_message_count,
        })
        print(rows[-1], "| turn 12 reply:", reply)
    with open("memory_comparison.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["memory_type", "recalled_class", "messages_sent_turn_12"])
        writer.writeheader()
        writer.writerows(rows)


def tool_chat():
    bot = HelpdeskBot(make_model(), memory_type="window", use_tools=True)
    rows, matched = [], 0
    for question, kind, course, months, siblings in TOOL_QUESTIONS:
        reply, seconds = bot.ask(question)
        rows.append({
            "question": question,
            "tool_called": "Y" if "fee_calculator" in bot.last_tools else "N",
            "answer": reply,
        })
        print(f"You: {question}\n{format_reply(reply, seconds)}\n")
        if kind == "fee":
            expected = calculate_fee(course, months, siblings)
            ok = str(expected) in reply.replace(",", "")
            matched += ok
            print(f"   expected Rs {expected} from calculate_fee -> {'match' if ok else 'MISMATCH'}\n")
    with open("tool_chat_log.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["question", "tool_called", "answer"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"{matched} of 3 fee totals match calculate_fee exactly")


def main():
    {"memory_chat": memory_chat, "compare": compare, "tool_chat": tool_chat}.get(
        sys.argv[1] if len(sys.argv) > 1 else "", lambda: sys.exit(__doc__)
    )()


if __name__ == "__main__":
    main()
