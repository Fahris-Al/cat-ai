
import os
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Aryabot 2.0", layout="centered")

st.markdown("""
    <style>
    .stApp, div[data-testid="stBottom"], div[data-testid="stBottom"] > div {
        background-color: #060d1f !important;
        color: #f0f6ff;
        font-family: sans-serif;
    }
    header[data-testid="stHeader"] {
        background: transparent;
    }
    .main-header, div[data-testid="stChatMessage"], div[data-testid="stChatInput"] {
        background-color: #0b1736 !important;
        border: 1px solid #38bdf8 !important;
        border-radius: 16px !important;
        box-shadow: 0 0 15px rgba(56, 189, 248, 0.25) !important;
    }
    .main-header {
        text-align: center;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    }
    .main-header h1 {
        color: #38bdf8;
        text-shadow: 0 0 10px rgba(56, 189, 248, 0.5);
        margin: 0;
    }
    .main-header p, div[data-testid="stChatInput"] textarea::placeholder {
        color: #93c5fd !important;
    }
    div[data-testid="stChatMessage"] p, div[data-testid="stChatInput"] textarea {
        color: #f0f6ff !important;
    }
    </style>
    <div class="main-header">
        <h1>Aryabot 2.0</h1>
        <p>Ask anything</p>
    </div>
""", unsafe_allow_html=True)

ai_client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

bot_rules = """
You are Aryabot 2.0, a helpful AI assistant.
Keep answers clear and concise.
Only mention Arya created you if directly asked who made you.
Never mention Google, Gemini, or any other AI company.
"""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if typed_message := st.chat_input("Message Aryabot 2.0..."):
    st.session_state.chat_history.append({"role": "user", "content": typed_message})
    with st.chat_message("user"):
        st.write(typed_message)

    with st.chat_message("assistant"):
        bot_reply = ai_client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=typed_message,
            config=types.GenerateContentConfig(system_instruction=bot_rules),
        )
        st.write(bot_reply.text)
        st.session_state.chat_history.append({"role": "assistant", "content": bot_reply.text})
