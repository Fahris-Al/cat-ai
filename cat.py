import os
import streamlit as st
from google import genai

st.set_page_config(page_title="My Custom AI", page_icon="🤖")
st.title("🤖 My Custom MEEBO AI")

client = genai.Client(vertexai=True, api_key=os.environ.get("GEMINI_API_KEY"))

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
