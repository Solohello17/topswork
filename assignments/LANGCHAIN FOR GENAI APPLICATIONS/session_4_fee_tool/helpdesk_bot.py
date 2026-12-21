"""Session 4: helpdesk bot with conversation memory and a custom fee tool.

BrightPath Coaching Academy (fictional). Builds on the Session 3 bot.

Setup:
    pip install langchain langchain-google-genai
    export GEMINI_API_KEY="your-key"      # never type the key into this file

Run:
    python helpdesk_bot.py            # chat, type 'exit' to stop
"""
import os
import time

from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from fee_tool import COURSES, TOOLS

CLASS_NAME = "BrightPath Coaching Academy"
MAX_QUESTION_CHARS = 300
FALLBACK = "Please call the office."
MEMORY_WINDOW = 6  # messages kept by the "window" memory (3 questions + 3 answers)

# Facts sent with every question: 3 courses (monthly fee_inr) and 3 batch timings.
FACTS = {
    "courses": COURSES,
    "batch_timings": {
        "Morning batch": "7:00 AM to 9:00 AM",
        "Afternoon batch": "2:00 PM to 4:00 PM",
        "Evening batch": "6:00 PM to 8:00 PM",
    },
}

SYSTEM = (
    "You are the helpdesk assistant of {class_name}, a coaching class.\n"
    "Facts (course fees are per month, in Rs):\n{facts}\n\n"
    f"Answer only from the facts and from what the user told you earlier in this conversation, "
    f"otherwise say: {FALLBACK}\n"
    "For any fee total that involves months or siblings, you MUST call the fee_calculator tool "
    "and quote its result exactly. Never do the arithmetic yourself.\n"
    "Keep answers under 40 words, show fees in Rs, and end with one polite closing line.\n"
    f"Remember: answer only from the facts and the conversation, otherwise say: {FALLBACK}"
)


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


def message_text(message):
    content = message.content
    if isinstance(content, list):
        content = "".join(p.get("text", "") if isinstance(p, dict) else str(p) for p in content)
    return content.strip()


class HelpdeskBot:
    """memory_type: "window" keeps only the last 6 messages, "full" keeps the whole history."""

    def __init__(self, model, memory_type="window", use_tools=False):
        assert memory_type in ("window", "full")
        self.memory_type = memory_type
        self.tools = {t.name: t for t in TOOLS} if use_tools else {}
        self.model = model.bind_tools(TOOLS) if use_tools else model
        self.prompt = ChatPromptTemplate.from_messages(
            [("system", SYSTEM), MessagesPlaceholder("history"), ("human", "{question}")]
        )
        self.history = []
        self.last_message_count = 0  # messages sent to the model on the last turn (system message not counted)
        self.last_tools = []  # names of the tools the model called on the last turn

    def _reply(self, question):
        messages = self.prompt.format_messages(
            class_name=CLASS_NAME, facts=FACTS, history=self.history, question=question
        )
        self.last_message_count = len(messages) - 1  # history + the new question
        self.last_tools = []
        for _ in range(4):  # at most a few tool rounds
            ai = self.model.invoke(messages)
            if not ai.tool_calls:
                return message_text(ai)
            messages.append(ai)
            for call in ai.tool_calls:
                self.last_tools.append(call["name"])
                messages.append(self.tools[call["name"]].invoke(call))  # a ToolMessage
        return FALLBACK

    def ask(self, question):
        """Never raises. Returns (reply, seconds)."""
        start = time.perf_counter()
        question = (question or "").strip()
        if not question:
            reply = "Please type a question."
        elif len(question) > MAX_QUESTION_CHARS:
            reply = f"Your question is too long ({len(question)} characters). Please keep it under {MAX_QUESTION_CHARS}."
        else:
            try:
                reply = self._reply(question)
                self.history += [HumanMessage(question), AIMessage(reply)]
                if self.memory_type == "window":
                    self.history = self.history[-MEMORY_WINDOW:]
            except Exception:
                reply = f"Sorry, I could not reach the assistant right now. {FALLBACK}"
        return reply, time.perf_counter() - start


def format_reply(reply, seconds):
    return f"Bot: {reply} ({seconds:.1f} s)"


def main():
    bot = HelpdeskBot(make_model(), memory_type="window", use_tools=True)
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
        print(format_reply(*bot.ask(question)))


if __name__ == "__main__":
    main()
