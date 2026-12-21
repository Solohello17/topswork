"""Session 3: command-line helpdesk chatbot for BrightPath Coaching Academy (fictional).

Setup:
    pip install langchain langchain-google-genai
    export GEMINI_API_KEY="your-key"      # never type the key into this file

Run:
    python helpdesk_bot.py            # chat, type 'exit' to stop
"""
import os
import time

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

CLASS_NAME = "BrightPath Coaching Academy"
MAX_QUESTION_CHARS = 300
FALLBACK = "Please call the office."

# 3 courses with fee_inr and 3 batch timings. Sent as facts with every question.
FACTS = {
    "courses": {
        "Maths Foundation (Class 9-10)": {"fee_inr": 12000},
        "Science Booster (Class 9-10)": {"fee_inr": 14500},
        "English Speaking Basics": {"fee_inr": 6000},
    },
    "batch_timings": {
        "Morning batch": "7:00 AM to 9:00 AM",
        "Afternoon batch": "2:00 PM to 4:00 PM",
        "Evening batch": "6:00 PM to 8:00 PM",
    },
}

RULE = f"Answer only from the facts, otherwise say: {FALLBACK}"

# v1: the first version of the system message (Task 3)
SYSTEM_V1 = (
    "You are the helpdesk assistant of {class_name}, a coaching class.\n"
    "Facts:\n{facts}\n\n"
    f"{RULE}\n"
    f"Remember: {RULE}"
)

# v2: tightened (Task 1). Under 40 words, one polite closing line, fees in Rs.
SYSTEM_V2 = (
    "You are the helpdesk assistant of {class_name}, a coaching class.\n"
    "Facts:\n{facts}\n\n"
    f"{RULE}\n"
    "Style rules: keep every answer under 40 words in total. Write fees in Rs "
    "(for example Rs 12000), never in any other currency form. End every answer "
    "with exactly one polite closing line, such as 'Happy to help!'.\n"
    f"Remember: {RULE} Under 40 words, fees in Rs, one polite closing line."
)

SYSTEMS = {"v1": SYSTEM_V1, "v2": SYSTEM_V2}


def make_model(api_key=None):
    from langchain_google_genai import ChatGoogleGenerativeAI

    api_key = api_key or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit("GEMINI_API_KEY is not set. Export it as an environment variable first.")
    return ChatGoogleGenerativeAI(
        model=os.environ.get("GEMINI_MODEL", "gemini-2.5-flash"),
        temperature=0,
        google_api_key=api_key,
    )


def build_chain(model, version="v2"):
    """Chat prompt template (system message + human message) | model | string parser."""
    prompt = ChatPromptTemplate.from_messages(
        [("system", SYSTEMS[version]), ("human", "{question}")]
    )
    return prompt | model | StrOutputParser()


def ask(chain, question):
    """Send one question through the chain. Never raises. Returns (reply, seconds)."""
    start = time.perf_counter()
    question = (question or "").strip()
    if not question:
        reply = "Please type a question."
    elif len(question) > MAX_QUESTION_CHARS:
        reply = f"Your question is too long ({len(question)} characters). Please keep it under {MAX_QUESTION_CHARS}."
    else:
        try:
            reply = chain.invoke(
                {"class_name": CLASS_NAME, "facts": FACTS, "question": question}
            ).strip()
        except Exception:  # wrong key, no internet, quota, anything the model call can raise
            reply = f"Sorry, I could not reach the assistant right now. {FALLBACK}"
    return reply, time.perf_counter() - start


def format_reply(reply, seconds):
    return f"Bot: {reply} ({seconds:.1f} s)"


def main():
    chain = build_chain(make_model(), "v2")
    print(f"Welcome to {CLASS_NAME} helpdesk. Type 'exit' to stop.")
    while True:
        try:
            question = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if question.strip().lower() == "exit":
            print("Bot: Goodbye!")
            break
        print(format_reply(*ask(chain, question)))


if __name__ == "__main__":
    main()
