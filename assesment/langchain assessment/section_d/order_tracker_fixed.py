"""Section D: corrected version. Changed lines are marked CHANGED."""
import re
import sys
import warnings
from pathlib import Path

from langchain_classic.chains import ConversationChain
from langchain_classic.memory import ConversationBufferMemory
from langchain_core.prompts import PromptTemplate

sys.path.append(str(Path(__file__).resolve().parents[1]))
from llm_config import get_llm

warnings.filterwarnings("ignore")  # CHANGED: hide deprecation warnings

ORDERS = {"#101": "Preparing", "#102": "Out for delivery", "#103": "Delivered"}

# CHANGED: the prompt now forbids guessing and handles missing orders
TEMPLATE = """You are an order tracking assistant for a food delivery app.
Order statuses are given in [square brackets], in this or an earlier message.
Use the conversation to work out which order a follow-up refers to. Only say an
order was not found if its bracket says "order not found". Never guess a status.
Answer in one sentence that names the order ID.
{history}
Human: {input}
AI:"""


def add_status(message, queried):
    # CHANGED: "#" is optional, so "order 102" and "what about 102?" also match
    ids = ["#" + n for n in re.findall(r"#?\b(\d{3,})\b", message)]
    for order_id in ids:
        queried.add(order_id)
        # CHANGED: unknown IDs sent the status "None" to the model
        status = ORDERS.get(order_id, "order not found")
        message += f" [status of {order_id}: {status}]"
    return message


def main():
    memory = ConversationBufferMemory()
    prompt = PromptTemplate(input_variables=["history", "input"], template=TEMPLATE)
    chain = ConversationChain(llm=get_llm(0), memory=memory, prompt=prompt)
    queried = set()
    while True:
        user = input("You: ")
        if user.strip().lower() == "quit":  # CHANGED: "Quit" or "quit " did not exit
            break
        print("Assistant:", chain.predict(input=add_status(user, queried)))
    print(f"Unique order IDs queried: {len(queried)}")


if __name__ == "__main__":
    main()
