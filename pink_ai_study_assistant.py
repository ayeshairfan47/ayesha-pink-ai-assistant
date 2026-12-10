
import streamlit as st
from google import genai

st.set_page_config(
    page_title="Pink AI Study Assistant",
    page_icon="🎀",
    layout="wide"
)

# PINK THEME DESIGN
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #851044, #B83275);
}

header[data-testid="stHeader"] {
    background: transparent;
}

h1, h2, h3, p, label {
    color: #FFFFFF;
}

h1 {
    text-align: center;
    font-size: 42px;
}

[data-testid="stSidebar"] {
    background-color: #70103E;
}

[data-testid="stSidebar"] * {
    color: white;
}

[data-testid="stChatMessage"] {
    background-color: #FCE4EF;
    border: 2px solid #F5B6D0;
    border-radius: 18px;
    padding: 15px;
    margin-bottom: 12px;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {
    color: #70103E !important;
}

[data-testid="stChatInput"] {
    background-color: #FCE4EF;
    border: 2px solid #F4A9CB;
    border-radius: 18px;
}

[data-testid="stChatInput"] textarea {
    color: #70103E !important;
}

.stButton button {
    background-color: #F4A9CB;
    color: #70103E;
    border: 2px solid #FFFFFF;
    border-radius: 15px;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #FFFFFF;
    color: #B83275;
}

[data-testid="stAlert"] {
    background-color: #FCE4EF;
    color: #70103E;
    border-radius: 15px;
}

hr {
    border-color: #F8BBD8;
}

</style>
""", unsafe_allow_html=True)

# TITLE
st.markdown("# 🎀 Pink AI Study Assistant")
st.markdown(
    "<p style='text-align:center;color:#FFE0EF;'>"
    "Your Cute AI Study Partner 💗</p>",
    unsafe_allow_html=True
)

# SESSION SETTINGS
if "connected" not in st.session_state:
    st.session_state.connected = False

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat" not in st.session_state:
    st.session_state.chat = None

# SIDEBAR
st.sidebar.title("🎀 My AI Assistant")
st.sidebar.write("Welcome Princess! 👑")

api_key = st.sidebar.text_input(
    "Gemini API Key",
    type="password",
    placeholder="Paste your API key"
)

if st.sidebar.button("Connect Gemini 💗"):
    if api_key:
        try:
            client = genai.Client(api_key=api_key)

            st.session_state.chat = client.chats.create(
                model="gemini-2.5-flash"
            )

            st.session_state.connected = True
            st.sidebar.success("Connected Successfully! 💗")

        except Exception as e:
            st.sidebar.error(f"Connection Error: {e}")
    else:
        st.sidebar.warning("Please enter your API key.")

st.sidebar.markdown("---")

if st.session_state.connected:
    st.sidebar.success("AI is Ready! 🌸")
else:
    st.sidebar.warning("Not Connected")

if st.sidebar.button("Clear Chat 🗑️"):
    st.session_state.messages = []
    st.rerun()

# CHAT AREA
st.markdown(
    "<h3 style='text-align:center;color:#FFE0EF;'>"
    "Hello Princess! 👑</h3>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#FFE0EF;'>"
    "Ask me anything about studies, Python or AI! ✨"
    "</p>",
    unsafe_allow_html=True
)

# SHOW CHAT HISTORY
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# USER INPUT
question = st.chat_input("Write your question here... 💬")

if question:
    if not st.session_state.connected:
        st.warning("Please connect Gemini first! 💗")
    else:
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Thinking Princess... ✨"):
                try:
                    response = st.session_state.chat.send_message(
                        question
                    )

                    answer = response.text or "No text response received."

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Something went wrong: {e}")
