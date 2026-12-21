"""Session 1, Task 1: call Gemini directly (no LangChain), prompts built by hand.

Setup:
    pip install google-genai
    export GEMINI_API_KEY="your-key"     # never type the key into this file

Run:
    python kirana_direct_call.py
"""
import os
import sys

from google import genai
from google.genai import types

MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")

# 5 fictional kirana products: (name, price_inr, pack_size)
PRODUCTS = [
    ("Sunrise Basmati Rice", 185, "1 kg"),
    ("Gopal Toor Dal", 142, "500 g"),
    ("Annapurna Whole Wheat Atta", 260, "5 kg"),
    ("Kesari Masala Chai", 95, "250 g"),
    ("Pahadi Groundnut Oil", 210, "1 litre"),
]

OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "direct_outputs.txt")


def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        sys.exit("GEMINI_API_KEY is not set. Export it as an environment variable first.")

    client = genai.Client(api_key=api_key)
    config = types.GenerateContentConfig(temperature=0)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
        for name, price_inr, pack_size in PRODUCTS:
            # Prompt built by hand with an f-string
            prompt = (
                f"Write a shelf description of exactly 20 words for this kirana product.\n"
                f"Product: {name}\n"
                f"Price: Rs {price_inr}\n"
                f"Pack size: {pack_size}"
            )
            response = client.models.generate_content(
                model=MODEL, contents=prompt, config=config
            )
            reply = (response.text or "").strip()

            out.write(f"PROMPT:\n{prompt}\n\nREPLY:\n{reply}\n")
            out.write("=" * 60 + "\n")
            print(f"{name}: {reply}")

    print(f"\nSaved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
