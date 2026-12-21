"""Runs the assignment's saved outputs. Usage: python run_experiments.py <first_run|v1|v2|edge>

    first_run -> helpdesk_first_run.txt   (Task 2: 3-question session, v1 prompt)
    v1        -> helpdesk_v1_log.csv      (Task 3: 10 fixed questions)
    v2        -> helpdesk_v2_log.csv      (Task 1: same 10 questions, tightened prompt)
    edge      -> helpdesk_edge_tests.txt  (Task 4: 5 edge-case inputs)

The answered_from_facts column is left blank: mark Y or N by hand, then run compare_versions.py.
"""
import csv
import sys

from helpdesk_bot import ask, build_chain, format_reply, make_model

# 6 answerable from the facts, 4 not
QUESTIONS = [
    ("What is the fee for Maths Foundation?", "answerable"),
    ("How much does the Science Booster course cost?", "answerable"),
    ("What is the fee for English Speaking Basics?", "answerable"),
    ("What time is the morning batch?", "answerable"),
    ("When does the evening batch start?", "answerable"),
    ("Is there an afternoon batch, and what are its timings?", "answerable"),
    ("Do you offer a coding course?", "not answerable"),
    ("Is there a discount for siblings?", "not answerable"),
    ("Who are the teachers for Science Booster?", "not answerable"),
    ("Where is the coaching centre located?", "not answerable"),
]

FIRST_RUN_QUESTIONS = [
    "What is the fee for Maths Foundation?",
    "What time is the evening batch?",
    "Do you have a hostel facility?",
]

EDGE_INPUTS = [
    ("empty input", ""),
    ("spaces only", "     "),
    ("over 300 characters", "Tell me about the fees and timings " * 10),
    ("Hindi with emoji", "फीस कितनी है? 🙏"),
    ("model error (deliberately wrong API key)", "What is the fee for Maths Foundation?"),
]


def write_log(version, path):
    chain = build_chain(make_model(), version)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["question", "answer", "answered_from_facts"])
        for question, _ in QUESTIONS:
            reply, seconds = ask(chain, question)
            print(f"You: {question}\n{format_reply(reply, seconds)}\n")
            writer.writerow([question, reply, ""])  # mark Y/N by hand
    print(f"Saved {path}. Now mark answered_from_facts as Y or N by hand.")


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else ""
    if which == "first_run":
        chain = build_chain(make_model(), "v1")
        with open("helpdesk_first_run.txt", "w", encoding="utf-8") as f:
            for q in FIRST_RUN_QUESTIONS:
                reply, seconds = ask(chain, q)
                block = f"You: {q}\n{format_reply(reply, seconds)}\n"
                print(block)
                f.write(block + "\n")
    elif which in ("v1", "v2"):
        write_log(which, f"helpdesk_{which}_log.csv")
    elif which == "edge":
        good = build_chain(make_model(), "v2")
        bad = build_chain(make_model(api_key="deliberately-wrong-key"), "v2")
        with open("helpdesk_edge_tests.txt", "w", encoding="utf-8") as f:
            for label, text in EDGE_INPUTS:
                chain = bad if label.startswith("model error") else good
                reply, seconds = ask(chain, text)
                shown = text if len(text) <= 60 else text[:60] + f"... [{len(text)} chars]"
                block = f"Case: {label}\nYou: {shown!r}\n{format_reply(reply, seconds)}\n"
                print(block)
                f.write(block + "\n")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
