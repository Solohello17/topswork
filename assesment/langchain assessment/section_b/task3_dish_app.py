"""Section B, Task 3: dish description generator.

Run:  streamlit run task3_dish_app.py
"""
import sys
from pathlib import Path

import streamlit as st

sys.path.append(str(Path(__file__).resolve().parents[1]))
from llm_config import get_llm  # noqa: E402

LENGTHS = {
    "Short": "1-2 sentences",
    "Medium": "3-4 sentences",
    "Long": "6-7 sentences",
}


def build_prompt(dish, cuisine, length):
    return (
        "You are a copywriter for a food delivery menu.\n"
        f"Dish name: {dish}\n"
        f"Cuisine type: {cuisine}\n"
        f"Length: {length} ({LENGTHS[length]})\n"
        "Write an appetising, customer-facing description of this dish. "
        "Return only the description. Do not invent prices, offers or "
        "health claims."
    )


def generate(prompt):
    print("----- PROMPT -----\n" + prompt + "\n------------------", flush=True)
    with st.spinner("Generating description..."):
        try:
            st.session_state.description = get_llm(0.7).invoke(prompt).content
        except Exception as exc:
            st.session_state.description = ""
            st.error(f"LLM request failed: {exc}")


st.title("Dish Description Generator")
dish = st.text_input("Dish Name", placeholder="Paneer Tikka Masala")
cuisine = st.text_input("Cuisine Type", placeholder="North Indian")
length = st.selectbox("Description Length", list(LENGTHS))

if st.button("Generate"):
    if dish.strip() and cuisine.strip():
        st.session_state.prompt = build_prompt(dish.strip(), cuisine.strip(), length)
        generate(st.session_state.prompt)
    else:
        st.warning("Enter both the dish name and the cuisine type.")

if st.session_state.get("prompt"):
    # Regenerate reuses the stored prompt, so nothing has to be typed again
    if st.button("Regenerate"):
        generate(st.session_state.prompt)

if st.session_state.get("description"):
    with st.container(border=True):
        st.write(st.session_state.description)
    st.caption(f"Character count: {len(st.session_state.description)}")
