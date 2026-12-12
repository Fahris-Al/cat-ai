import os
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Aryabot 2.0", layout="centered")

st.markdown("""
    <style>
    .stApp {
        background-color: #060d1f;
        color: #f0f6ff;
        font-family: sans-serif;
    }
    .header-box {
        background-color: #0b1736;
        border: 2px solid #38bdf8;
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        margin-bottom: 20px;
        box-shadow: 0 0 15px rgba(56, 189, 248, 0.25);
    }
    .header-box h1 {
        color: #38bdf8;
        margin: 0;
    }
    .chat-box {
        background-color: #0b1736;
        border: 1px solid #38bdf8;
        border-radius: 15px;
        padding: 15px;
        margin-bottom: 12px;
        box-shadow: 0 0 10px rgba(56, 189, 248, 0.15);
    }
    .sender-name {
        color: #38bdf8;
        font-weight: bold;
        margin-bottom: 5px;
    }
    </style>

    <div class="header-box">
        <h1>Aryabot 2.0</h1>
        <p>Ask anything</p>
    </div>
""", unsafe_allow_html=True)

ai_client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

bot_rules = """
You are Aryabot 2.0, a smart and friendly AI assistant built by Arya.
- Arya is a young coder who builds websites and AI projects using Python, HTML, and CSS.
- Keep your answers natural, clear, and helpful.
- Do not randomly bring up Arya during normal questions, but if someone asks who made you or says "I'm Arya", respond warmly and give Arya credit as your creator.
- Never mention Google, Gemini, or any other AI company.
"""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    st.markdown(f"""
        <div class="chat-box">
            <div class="sender-name">{message['name']}</div>
            <div>{message['content']}</div>
        </div>
    """, unsafe_allow_html=True)

typed_message = st.chat_input("Message Aryabot 2.0...")

if typed_message:
    st.session_state.chat_history.append({"name": "You", "content": typed_message})
    st.markdown(f"""
        <div class="chat-box">
            <div class="sender-name">You</div>
            <div>{typed_message}</div>
        </div>
    """, unsafe_allow_html=True)

    bot_reply = ai_client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=typed_message,
        config=types.GenerateContentConfig(system_instruction=bot_rules),
    )

    st.session_state.chat_history.append({"name": "Aryabot", "content": bot_reply.text})
    st.markdown(f"""
        <div class="chat-box">
            <div class="sender-name">Aryabot</div>
            <div>{bot_reply.text}</div>
        </div>
    """, unsafe_allow_html=True)
