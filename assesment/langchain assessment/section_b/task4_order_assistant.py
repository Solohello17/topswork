"""Section B, Task 4: multi-turn food order assistant with memory.

Run:  python task4_order_assistant.py          (five scripted turns, then exit)
      python task4_order_assistant.py --chat   (type your own messages)
"""
import sys
import warnings
from pathlib import Path

from langchain_classic.chains import ConversationChain
from langchain_classic.memory import ConversationBufferMemory
from langchain_core.prompts import PromptTemplate

sys.path.append(str(Path(__file__).resolve().parents[1]))
from llm_config import get_llm  # noqa: E402

warnings.filterwarnings("ignore")  # ConversationChain is deprecated but required

TEMPLATE = """You are a helpful agent for 'QuickBite Food Delivery'.
Once the user tells you their delivery address or dietary preference, remember
it and refer to it in later turns. Never ask again for something already given.
Keep replies short and friendly.

Conversation so far:
{history}
User: {input}
QuickBite:"""

SCRIPT = [
    "Hi, my address is 14 Lake View Road, Satellite, Ahmedabad.",
    "I am vegetarian.",
    "Can you recommend something for dinner?",
    "Where will you deliver it, and does it fit my diet?",
    "Unrelated question: what is the capital of Japan?",
    "exit",
]


def main():
    memory = ConversationBufferMemory(memory_key="history")
    prompt = PromptTemplate(input_variables=["history", "input"], template=TEMPLATE)
    assert memory.memory_key in prompt.input_variables, "memory_key mismatch"
    chain = ConversationChain(llm=get_llm(), memory=memory, prompt=prompt)

    interactive = "--chat" in sys.argv
    script = iter(SCRIPT)
    turns = 0
    while True:
        user = input("User: ").strip() if interactive else next(script)
        if not interactive:
            print(f"User: {user}")
        if user.lower() == "exit":
            break
        if not user:
            continue
        print(f"QuickBite: {chain.predict(input=user).strip()}\n")
        turns += 1

    print(f"\nTotal turns: {turns}")
    print("----- Memory buffer -----")
    print(memory.buffer)


if __name__ == "__main__":
    main()
