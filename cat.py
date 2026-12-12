import os
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Aryabot 2.0", layout="centered")

st.markdown("""
    <style>
    @import url('https://googleapis.com');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    .stApp {
        background-color: #050505;
        color: #f8fafc;
    }
    header[data-testid="stHeader"] {
        background: transparent;
    }
    .block-container {
        max-width: 750px;
        margin: 0 auto;
        padding-top: 2rem;
    }
    .main-header {
        text-align: center;
        padding: 1.75rem 1.5rem;
        background-color: #0a0a0a;
        border: 1px solid #00f5d4;
        border-radius: 16px;
        box-shadow: 0 0 18px rgba(0, 245, 212, 0.25);
        margin-bottom: 1.75rem;
    }
    .main-header h1 {
        font-size: 2rem;
        font-weight: 700;
        color: #00f5d4;
        text-shadow: 0 0 12px rgba(0, 245, 212, 0.55);
        margin: 0;
        letter-spacing: -0.02em;
    }
    .main-header p {
        font-size: 0.95rem;
        color: #94a3b8;
        margin-top: 0.4rem;
        margin-bottom: 0;
    }
    div[data-testid="stChatMessage"] {
        background-color: #0d0d0d;
        border: 1px solid rgba(0, 245, 212, 0.3);
        border-radius: 16px;
        padding: 1rem 1.25rem;
        margin-bottom: 0.85rem;
        box-shadow: 0 0 10px rgba(0, 245, 212, 0.08);
    }
    div[data-testid="stChatMessage"] p {
        color: #f1f5f9;
        line-height: 1.6;
    }
    div[data-testid="stBottom"] {
        background-color: #050505;
    }
    div[data-testid="stChatInput"] {
        border: 1px solid #00f5d4;
        border-radius: 24px;
        background-color: #0d0d0d;
        box-shadow: 0 0 12px rgba(0, 245, 212, 0.2);
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="main-header">
        <h1>Aryabot 2.0</h1>
        <p>Ask anything</p>
    </div>
""", unsafe_allow_html=True)

my_api_key = os.environ.get("GEMINI_API_KEY")
ai_client = genai.Client(api_key=my_api_key)

bot_rules = """
You are Aryabot 2.0, a smart, helpful, and natural-sounding AI assistant.
- Keep your answers clear, concise, and helpful.
- Do NOT repeatedly bring up your name or who created you during normal conversation.
- ONLY mention that Arya created you if the user specifically asks who made or built you.
- Never mention Google, Gemini, or any other AI company.
"""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

typed_message = st.chat_input("Message Aryabot 2.0...")

if typed_message:
    st.session_state.chat_history.append({"role": "user", "content": typed_message})
    with st.chat_message("user"):
        st.write(typed_message)

    with st.chat_message("assistant"):
        bot_reply = ai_client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=typed_message,
            config=types.GenerateContentConfig(
                system_instruction=bot_rules
            ),
        )
        st.write(bot_reply.text)
        st.session_state.chat_history.append({"role": "assistant", "content": bot_reply.text})
