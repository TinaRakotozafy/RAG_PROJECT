import streamlit as st
from src.monitoring.logfire_config import *

from src.rag.assistant import PaymentOpsAssistant

assistant = PaymentOpsAssistant()

st.set_page_config(
    page_title="PaymentOps AI",
    page_icon="💳",
    layout="wide"
)

st.title("💳 PaymentOps AI")
st.write("Operational assistant for Digital Payments and Mobile Money")

question = st.text_input(
    "Ask a question",
    placeholder="Example: How do I activate a wallet?"
)

if st.button("Ask"):

    with st.spinner("Searching knowledge base..."):

        result = assistant.answer(question)
        st.subheader("Answer")
        st.write(result["answer"])