import streamlit as st
from sys_chatbot import chatbot_local, log_chat

# ===================== CONFIG UI =====================
st.set_page_config(page_title="AI Chatbot Lokal Dark Mode", layout="wide")
st.markdown(
    """
    <style>
    body { background-color: #121212; color: #FFFFFF; }
    .user-bubble { background-color: #1E88E5; color: #FFFFFF; padding:10px; border-radius:15px; max-width:70%; margin:5px; }
    .bot-bubble { background-color: #424242; color: #FFFFFF; padding:10px; border-radius:15px; max-width:70%; margin:5px; }
    [data-testid="stSidebar"] { background-color:#1E1E1E; color:#FFFFFF; }
    .stTextInput>div>div>input { background-color:#2C2C2C; color:#FFFFFF; }
    </style>
    """, unsafe_allow_html=True
)

st.title("🤖 AI Chatbot GPT-2")

# ===================== SESSION STATE =====================
if "messages" not in st.session_state:
    st.session_state.messages = []

# ===================== SIDEBAR =====================
with st.sidebar:
    st.header("Riwayat Percakapan")
    if st.button("Clear History"):
        st.session_state.messages = []
        st.success("History chat dihapus.")

# ===================== INPUT USER =====================
user_input = st.text_input("Ketik pesan...")

if st.button("Kirim") and user_input.strip() != "":
    bot_response = chatbot_local(user_input)
    st.session_state.messages.append({"user": user_input, "bot": bot_response})
    log_chat(user_input, bot_response)

# ===================== CHAT BUBBLE =====================
for chat in st.session_state.messages:
    # User bubble (kanan)
    st.markdown(
        f"<div style='display:flex; justify-content:flex-end;'><div class='user-bubble'>{chat['user']}</div></div>",
        unsafe_allow_html=True
    )
    # Bot bubble (kiri)
    st.markdown(
        f"<div style='display:flex; justify-content:flex-start;'><div class='bot-bubble'>{chat['bot']}</div></div>",
        unsafe_allow_html=True
    )

# ===================== SCROLL OTOMATIS =====================
st.markdown("<script>window.scrollTo(0, document.body.scrollHeight);</script>", unsafe_allow_html=True)
