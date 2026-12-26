
import streamlit as st
import requests

st.set_page_config(
    page_title="SmolLM2 AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 My AI Chatbot")
st.write("Powered by SmolLM2-135M-Instruct")

API_URL = st.secrets["API_URL"] + "/generate"
API_KEY = st.secrets["API_KEY"]

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User input
prompt = st.chat_input("Ask me anything...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):

        with st.spinner("AI is thinking..."):

            try:
                response = requests.post(
                    API_URL,
                    json={"prompt": prompt},
                    headers={"x-api-key": API_KEY},
                    timeout=120
                )

                response.raise_for_status()

                answer = response.json()["response"]

                st.write(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except requests.exceptions.RequestException as e:
                st.error(f"API Error: {e}")
