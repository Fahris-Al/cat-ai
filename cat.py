import os
import json
import streamlit as st
import streamlit.components.v1 as components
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
        background-color: #ffffff;
        color: #1f2937;
    }
    header[data-testid="stHeader"] {
        background: transparent;
    }
    .main-header {
        text-align: center;
        padding: 1.5rem 0 2rem 0;
        border-bottom: 1px solid #f3f4f6;
        margin-bottom: 1.5rem;
    }
    .main-header h1 {
        font-size: 1.85rem;
        font-weight: 600;
        color: #111827;
        margin: 0;
        letter-spacing: -0.02em;
    }
    .main-header p {
        font-size: 0.95rem;
        color: #6b7280;
        margin-top: 0.35rem;
    }
    div[data-testid="stChatMessage"] {
        background-color: #f9fafb;
        border: 1px solid #f3f4f6;
        border-radius: 16px;
        padding: 1rem 1.25rem;
        margin-bottom: 0.75rem;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.03);
    }
    div[data-testid="stChatInput"] {
        border-radius: 24px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="main-header">
        <h1>Aryabot 2.0</h1>
        <p>Ask anything, type or use your voice</p>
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

if "last_voice_id" not in st.session_state:
    st.session_state.last_voice_id = None

def speak_text(reply_text):
    clean_text = reply_text.replace("*", "").replace("#", "").replace("\n", " ")
    safe_json_text = json.dumps(clean_text)
    components.html(f"""
        <script>
            window.speechSynthesis.cancel();
            var msg = new SpeechSynthesisUtterance({safe_json_text});
            msg.lang = 'en-US';
            msg.rate = 1.0;
            window.speechSynthesis.speak(msg);
        </script>
    """, height=0)

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

voice_recording = st.audio_input("Voice input")
typed_message = st.chat_input("Message Aryabot 2.0...")

if voice_recording and voice_recording.file_id != st.session_state.last_voice_id:
    st.session_state.last_voice_id = voice_recording.file_id
    audio_bytes = voice_recording.read()

    st.session_state.chat_history.append({"role": "user", "content": "Voice message"})
    with st.chat_message("user"):
        st.write("Voice message")

    with st.chat_message("assistant"):
        audio_part = types.Part.from_bytes(data=audio_bytes, mime_type="audio/wav")
        bot_reply = ai_client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=["Listen to this voice message and answer it naturally.", audio_part],
            config=types.GenerateContentConfig(
                system_instruction=bot_rules
            ),
        )
        st.write(bot_reply.text)
        speak_text(bot_reply.text)
        st.session_state.chat_history.append({"role": "assistant", "content": bot_reply.text})

elif typed_message:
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
        speak_text(bot_reply.text)
        st.session_state.chat_history.append({"role": "assistant", "content": bot_reply.text})
