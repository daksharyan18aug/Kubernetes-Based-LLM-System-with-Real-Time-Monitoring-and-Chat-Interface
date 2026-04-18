import streamlit as st
import requests
import time

OLLAMA_URL = "http://localhost:11434"

st.set_page_config(
    page_title="Open Source LLM Chat",
    page_icon="!",
    layout="wide"
)

st.title(" Mistral 7B — Running on Kubernetes")
st.caption("Powered by Ollama | Deployed on Docker Desktop Kubernetes")

# Sidebar info
with st.sidebar:
    st.header("ℹ Model Info")
    st.success(" Mistral 7B Running")
    st.info("🐳 Deployed on Kubernetes")
    st.warning("⚡ Local Inference")
    st.divider()
    st.header("💬 Sample Questions")
    if st.button("Which model are you?"):
        st.session_state.sample = "Which model are you?"
    if st.button("Write a Python function to reverse a string"):
        st.session_state.sample = "Write a Python function to reverse a string?"
    if st.button("Explain Kubernetes"):
        st.session_state.sample = "Explain Kubernetes in simple terms"
    if st.button("What is RAG?"):
        st.session_state.sample = "What is RAG in the context of LLMs?"
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle sample question clicks
if "sample" in st.session_state and st.session_state.sample:
    prompt = st.session_state.sample
    st.session_state.sample = None
else:
    prompt = st.chat_input("Ask Mistral anything...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner(" Mistral is thinking..."):
            try:
                start_time = time.time()
                response = requests.post(
                    f"{OLLAMA_URL}/api/chat",
                    json={
                        "model": "mistral",
                        "messages": st.session_state.messages,
                        "stream": False
                    },
                    timeout=120
                )
                elapsed = time.time() - start_time

                if response.status_code == 200:
                    data = response.json()
                    reply = data["message"]["content"]
                    st.markdown(reply)
                    st.caption(f"⏱️ Response time: {elapsed:.2f}s | Model: Mistral 7B | Running on K8s")
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": reply
                    })
                else:
                    st.error(f"Error {response.status_code}: {response.text}")
            except Exception as e:
                st.error(f" Connection error: {e}")
                st.info("Make sure port-forward is running: kubectl port-forward svc/ollama-service 11434:11434 -n llm")