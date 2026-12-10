import streamlit as st
from google import genai

st.set_page_config(
    page_title="Ayesha Pink AI Assistant",
    page_icon="🎀",
    layout="wide"
)

# Pink page background + white chat bubbles with dark readable text
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #851044, #B83275);
}
header[data-testid="stHeader"] { background: transparent; }
h1, h2, h3, p, label { color: #FFFFFF; }
h1 { text-align: center; font-size: 42px; }
[data-testid="stSidebar"] { background-color: #70103E; }
[data-testid="stSidebar"] * { color: white; }

[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    border: 2px solid #F5B6D0;
    border-radius: 18px;
    padding: 15px;
    margin-bottom: 12px;
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] em,
[data-testid="stChatMessage"] code {
    color: #54142F !important;
}
[data-testid="stChatInput"] {
    background: #FFFFFF;
    border: 2px solid #F4A9CB;
    border-radius: 18px;
}
[data-testid="stChatInput"] textarea { color: #54142F !important; }
.stButton button {
    background: #F4A9CB;
    color: #70103E;
    border: 2px solid #FFFFFF;
    border-radius: 15px;
    font-weight: bold;
}
.stButton button:hover { background: #FFFFFF; color: #B83275; }
[data-testid="stAlert"] {
    background: #FFFFFF;
    color: #54142F;
    border-radius: 15px;
}
hr { border-color: #F8BBD8; }
</style>
""", unsafe_allow_html=True)

MODEL_NAME = "gemini-3.5-flash-lite"

st.markdown("# 🎀 Ayesha Pink AI Assistant")
st.markdown(
    "<p style='text-align:center;color:#FFE0EF;'>"
    "Your Cute AI Study Partner 💗</p>",
    unsafe_allow_html=True
)

# Read the key from Streamlit Cloud Secrets.
# In Streamlit Cloud, add: GEMINI_API_KEY = "your-real-key"
api_key = None
try:
    api_key = st.secrets.get("GEMINI_API_KEY")
except Exception:
    api_key = None

# Optional local fallback for running on your own computer.
if not api_key:
    api_key = st.sidebar.text_input(
        "Gemini API Key (local use only)",
        type="password",
        placeholder="Paste your API key"
    )

st.sidebar.title("🎀 My AI Assistant")
st.sidebar.write("Welcome! 👑")
if api_key:
    st.sidebar.success("Gemini key found")
else:
    st.sidebar.warning("Gemini key not configured")

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("Clear Chat 🗑️"):
    st.session_state.messages = []
    st.rerun()

st.markdown(
    "<h3 style='text-align:center;color:#FFE0EF;'>Hello! 👑</h3>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align:center;color:#FFE0EF;'>"
    "Ask me anything about studies, Python or AI! ✨</p>",
    unsafe_allow_html=True
)

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Write your question here... 💬")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    if not api_key:
        st.warning(
            "Gemini API key is missing. Add GEMINI_API_KEY in "
            "Streamlit app Settings → Secrets, then reboot the app."
        )
    else:
        with st.chat_message("assistant"):
            with st.spinner("Thinking... ✨"):
                try:
                    # Create a fresh client for this request. Do not keep a
                    # Chat/session client in Streamlit session_state.
                    client = genai.Client(api_key=api_key)

                    # Send the conversation history as contents so the model
                    # can respond with context, without reusing a closed chat.
                    contents = [
                        {"role": "user" if m["role"] == "user" else "model",
                         "parts": [{"text": m["content"]}]}
                        for m in st.session_state.messages
                    ]

                    response = client.models.generate_content(
                        model=MODEL_NAME,
                        contents=contents
                    )
                    answer = response.text or "I couldn't generate a text reply."
                    st.markdown(answer)
                    st.session_state.messages.append(
                        {"role": "assistant", "content": answer}
                    )
                    try:
                        client.close()
                    except Exception:
                        pass

                except Exception as e:
                    st.error(f"Something went wrong: {e}")
