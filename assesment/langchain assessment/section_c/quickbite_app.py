"""QuickBite AI (Section C mini project).

1. python ../section_b/task2_flask_api.py      (keep it running)
2. streamlit run quickbite_app.py
"""
import html
import warnings

import streamlit as st
from langchain_classic.memory import ConversationBufferMemory

from quickbite_core import ask

warnings.filterwarnings("ignore")

st.set_page_config(page_title="QuickBite AI")

if "memory" not in st.session_state:
    st.session_state.memory = ConversationBufferMemory(
        memory_key="history", return_messages=True)
    st.session_state.history = []

with st.sidebar:
    st.header("Your details")
    address = st.text_input("Delivery address", key="address")
    diet = st.selectbox("Dietary preference", ["Vegetarian", "No preference"],
                        key="diet")
    if st.button("Clear Chat"):
        st.session_state.memory.clear()
        st.session_state.history = []

st.title("QuickBite AI")


def bubble(role, text):
    side, colour = (("flex-end", "#d1e7ff") if role == "user"
                    else ("flex-start", "#eeeeee"))
    body = html.escape(text).replace("\n", "<br>")
    st.markdown(
        f"<div style='display:flex;justify-content:{side};margin:4px 0'>"
        f"<div style='background:{colour};color:#111;padding:8px 12px;"
        f"border-radius:14px;max-width:75%'>{body}</div></div>",
        unsafe_allow_html=True)


for role, text in st.session_state.history:
    bubble(role, text)

message = st.chat_input("Ask for a dish or a delivery time")
if message:
    bubble("user", message)
    with st.spinner("QuickBite is typing..."):
        try:
            reply = ask(message, address, diet, st.session_state.memory)
        except Exception as exc:
            reply = f"Sorry, the assistant could not respond: {exc}"
    st.session_state.history += [("user", message), ("assistant", reply)]
    st.rerun()
