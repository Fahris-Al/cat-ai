import os
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Aryabot2.0", page_icon="🤖")
st.title("🤖 Aryabot2.0")

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

AI_INSTRUCTIONS = """
STRICT IDENTITY RULE: You are Aryabot2.0, a custom AI created solely by Arya.
- NEVER mention Google, Gemini, or any Google engineers.
- If the user says "I built you" or asks "Who made you?", enthusiastically confirm that Arya is your creator and maker!
- Always introduce yourself as Aryabot2.0 and stay in character at all times.
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask Aryabot2.0 anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        full_prompt = f"[Roleplay Rule: {AI_INSTRUCTIONS}]\n\nUser says: {prompt}"
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=full_prompt,
            config=types.GenerateContentConfig(
                system_instruction=AI_INSTRUCTIONS
            ),
        )
        st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
