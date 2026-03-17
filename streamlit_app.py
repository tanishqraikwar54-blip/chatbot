import streamlit as st
import os
from bot_logic import LegalBot

# Page configuration
st.set_page_config(
    page_title="Indian Legal Assistant AI",
    page_icon="⚖️",
    layout="centered"
)

# Custom CSS for Premium Design
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stTextInput>div>div>input {
        background-color: #262730;
        color: white;
    }
    .stChatMessage {
        border-radius: 10px;
        margin-bottom: 15px;
    }
    .stChatMessage.user {
        background-color: #1e3a8a;
        border-left: 5px solid #3b82f6;
    }
    .stChatMessage.assistant {
        background-color: #1e293b;
        border-left: 5px solid #00c6ff;
    }
    h1 {
        background: linear-gradient(45deg, #00c6ff, #0072ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
    }
    .sidebar .sidebar-content {
        background-image: linear-gradient(#2e7bcf,#2e7bcf);
        color: white;
    }
</style>
""", unsafe_allow_html=True)

st.title("⚖️ Indian Legal Assistant")
st.markdown("### Specialized AI Guidance on Indian Law (BNS/IPC/BNSS/CrPC)")

# Sidebar for API Key and Info
with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("Enter Gemini API Key", type="password", value=os.getenv("GEMINI_API_KEY", ""))
    if api_key:
        os.environ["GEMINI_API_KEY"] = api_key
    
    st.info("""
    **How to use:**
    1. Describe your situation in detail.
    2. The AI will identify issues and applicable laws.
    3. Note: This is NOT legal advice.
    """)
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.session_state.bot = None
        st.rerun()

# Initialize Chat
if "messages" not in st.session_state:
    st.session_state.messages = []

if "bot" not in st.session_state or st.session_state.bot is None:
    if api_key:
        try:
            st.session_state.bot = LegalBot(api_key)
        except Exception as e:
            st.error(f"Failed to initialize bot: {e}")
    else:
        st.warning("Please enter your Gemini API Key in the sidebar to start.")

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
if prompt := st.chat_input("Explain your situation..."):
    if not st.session_state.get("bot"):
        st.error("Bot not initialized. Please provide an API key.")
    else:
        # User message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Assistant message
        with st.chat_message("assistant"):
            with st.spinner("AI is analyzing legal sections..."):
                response = st.session_state.bot.get_response(prompt)
                if response.startswith("Error:"):
                    st.error(response)
                else:
                    st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
