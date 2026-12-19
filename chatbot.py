
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

API_KEY = os.getenv("GEMINI_API_KEY")


def show_chatbot():

    st.title("🤖 AI Student Chatbot")
    st.write("Your personal AI assistant for academics, programming and placement preparation.")

    if not API_KEY:
        st.error("Gemini API key not found. Check your .env file.")
        return

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    client = genai.Client(api_key=API_KEY)

    # Display previous messages
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # User input
    user_input = st.chat_input("Ask your question...")

    if user_input:

        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.write(user_input)

        try:
            with st.chat_message("assistant"):
                with st.spinner("Generating answer..."):

                    # Include previous conversation for context
                    history = [
                        {
                            "role": "user" if msg["role"] == "user" else "model",
                            "parts": [{"text": msg["content"]}]
                        }
                        for msg in st.session_state.chat_history[:-1]
                    ]

                    chat = client.chats.create(
                        model="gemini-3.5-flash-lite",
                        history=history
                    )

                    response = chat.send_message(user_input)
                    answer = response.text or "No response generated."

                    st.write(answer)

            st.session_state.chat_history.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:
            st.error(f"Gemini Error: {e}")

    if st.button("🗑️ Clear Conversation"):
        st.session_state.chat_history = []
        st.rerun()
