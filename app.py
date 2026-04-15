import streamlit as st
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

from agent import agent

st.set_page_config(page_title="AI Agent", page_icon="🤖")

st.title("🤖 Real AI Agent Demo")

# 🔥 Clear Chat Button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []

# Initialize memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Type your request...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    # 🔥 Loading spinner
    with st.spinner("Thinking..."):
        try:
            response = agent(user_input)
        except Exception as e:
            response = f"⚠️ Error: {str(e)}"

    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.markdown(response)

import os

print("API KEY:", os.getenv("OPENROUTER_API_KEY"))
print("FORM URL:", os.getenv("GOOGLE_FORM_URL"))