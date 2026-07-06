import streamlit as st
from chatbot import get_response

st.set_page_config(
    page_title="AI FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI FAQ Chatbot")

st.write(
    "Ask any question. This chatbot is powered by Google Gemini AI."
)

question = st.text_input("Enter your question")

if st.button("Ask"):
    if question.strip():

        with st.spinner("Thinking..."):
            answer = get_response(question)

        st.success(answer)

    else:
        st.warning("Please enter a question.")