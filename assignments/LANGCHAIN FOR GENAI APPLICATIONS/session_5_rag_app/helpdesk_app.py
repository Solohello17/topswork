"""Task 4: Streamlit chat app on top of the RAG chain. Run locally only: streamlit run helpdesk_app.py"""
import streamlit as st
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from rag_core import RAG_SYSTEM, format_context, get_chat_model, get_store, retrieve


@st.cache_resource  # load ChromaDB and the model once, not on every rerun
def load_rag():
    store = get_store()
    prompt = ChatPromptTemplate.from_messages([("system", RAG_SYSTEM), ("human", "{question}")])
    return store, prompt | get_chat_model() | StrOutputParser()


def answer(question):
    store, chain = load_rag()
    chunks = retrieve(store, question)
    reply = chain.invoke({"context": format_context(chunks), "question": question})
    return reply.strip(), chunks


def show_chunks(chunks):
    with st.expander("Retrieved chunks"):
        for cid, text in chunks:
            st.markdown(f"**{cid}**")
            st.write(text)


st.set_page_config(page_title="BrightPath Helpdesk", page_icon="🎓")
st.title("BrightPath Coaching Academy Helpdesk")
st.caption("Answers come only from the academy prospectus.")

if "messages" not in st.session_state:  # chat history lives in st.session_state
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])
        if message.get("chunks"):
            show_chunks(message["chunks"])

if question := st.chat_input("Ask about fees, timings, admission, refunds..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)
    with st.chat_message("assistant"):
        try:
            reply, chunks = answer(question)
        except Exception:
            reply, chunks = "Sorry, I could not reach the assistant right now. Please call the office.", []
        st.write(reply)
        if chunks:
            show_chunks(chunks)
    st.session_state.messages.append({"role": "assistant", "content": reply, "chunks": chunks})
