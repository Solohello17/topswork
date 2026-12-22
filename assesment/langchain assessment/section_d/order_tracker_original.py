"""Section D: AI first version, kept unchanged."""
import re
import sys
from pathlib import Path

from langchain_classic.chains import ConversationChain
from langchain_classic.memory import ConversationBufferMemory
from langchain_core.prompts import PromptTemplate

sys.path.append(str(Path(__file__).resolve().parents[1]))
from llm_config import get_llm

ORDERS = {"#101": "Preparing", "#102": "Out for delivery", "#103": "Delivered"}

TEMPLATE = """You are an order tracking assistant for a food delivery app.
{history}
Human: {input}
AI:"""


def add_status(message, queried):
    ids = re.findall(r"#\d+", message)
    for order_id in ids:
        queried.add(order_id)
        message += f" [status of {order_id}: {ORDERS.get(order_id)}]"
    return message


def main():
    memory = ConversationBufferMemory()
    prompt = PromptTemplate(input_variables=["history", "input"], template=TEMPLATE)
    chain = ConversationChain(llm=get_llm(0), memory=memory, prompt=prompt)
    queried = set()
    while True:
        user = input("You: ")
        if user == "quit":
            break
        print("Assistant:", chain.predict(input=add_status(user, queried)))
    print(f"Unique order IDs queried: {len(queried)}")


if __name__ == "__main__":
    main()
