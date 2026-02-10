import streamlit as st
import requests

# 🔑 Your OpenRouter API Key
OPENROUTER_API_KEY = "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"

# API endpoint
url = "https://openrouter.ai/api/v1/chat/completions"

# Page title
st.title("🤖 Simple AI Chatbot")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show old messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Type your message...")

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    # Prepare request
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-3.5-turbo",  # you can change model
        "messages": st.session_state.messages
    }

    # Send request
    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    # Extract reply
    reply = result["choices"][0]["message"]["content"]

    # Add assistant message
    st.session_state.messages.append({"role": "assistant", "content": reply})

    with st.chat_message("assistant"):
        st.markdown(reply)
