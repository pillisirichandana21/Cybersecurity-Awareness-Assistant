
import streamlit as st
from rag_engine import get_answer

# Page configuration
st.set_page_config(
    page_title="Cybersecurity Awareness Assistant",
    page_icon="🔐",
    layout="centered"
)

# Application title
st.title("🔐 Cybersecurity Awareness Assistant")

st.write(
    "Ask questions about cybersecurity, online safety, "
    "password security, phishing, malware and more."
)

st.info(
    "This assistant provides cybersecurity awareness "
    "information using a local knowledge base."
)

# User input
question = st.text_input(
    "Enter your cybersecurity question:",
    placeholder="Example: How can I identify phishing emails?"
)

# Generate answer
if st.button("Get Answer"):
    if question.strip():
        with st.spinner("Searching for relevant information..."):
            try:
                answer = get_answer(question)

                st.subheader("Answer")
                st.write(answer)

            except Exception as e:
                st.error(f"An error occurred: {e}")
    else:
        st.warning("Please enter a question first.")

# Footer
st.divider()
st.caption("Cybersecurity Awareness Assistant | Week 3 Project")
