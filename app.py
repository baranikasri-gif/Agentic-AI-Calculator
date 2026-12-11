
import streamlit as st
from pathlib import Path
from agent import ask_calculator

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="ZenixAI | Smart Calculator",
    page_icon="🐉",
    layout="wide"
)

DRAGON_PATH = Path(__file__).parent / "dragon.png"

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- PREMIUM NEON CSS ----------------
st.markdown("""
<style>

/* Main background */
.stApp {
    background:
        radial-gradient(circle at 15% 15%, #32145c 0%, transparent 35%),
        radial-gradient(circle at 85% 85%, #102b4f 0%, transparent 35%),
        linear-gradient(135deg, #10091d, #160d29, #090f20);
    color: white;
}

/* Remove default header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1b1030, #100b1d);
    border-right: 1px solid #542b85;
}

section[data-testid="stSidebar"] * {
    color: #eee5ff;
}

/* Main title */
.main-title {
    text-align: center;
    font-size: 43px;
    font-weight: 800;
    color: #ffffff;
    text-shadow: 0 0 10px #a855f7, 0 0 25px #7c3aed;
    margin-bottom: 0;
}

.subtitle {
    text-align: center;
    color: #c4b5fd;
    font-size: 15px;
    margin-bottom: 25px;
}

/* Status pill */
.status-pill {
    width: fit-content;
    margin: 10px auto 25px auto;
    padding: 8px 18px;
    border: 1px solid #8b5cf6;
    border-radius: 30px;
    color: #67e8f9;
    background: rgba(91, 33, 182, 0.18);
    box-shadow: 0 0 12px rgba(139, 92, 246, 0.3);
    font-size: 13px;
}

/* Welcome heading */
.welcome-title {
    text-align: center;
    font-size: 30px;
    font-weight: 700;
    color: white;
    margin-top: 8px;
}

.welcome-subtitle {
    text-align: center;
    color: #c4b5fd;
    font-size: 16px;
}

/* Suggestion buttons */
.stButton > button {
    background: linear-gradient(135deg, #54228c, #31205e);
    color: white !important;
    border: 1px solid #9b5cff;
    border-radius: 14px;
    transition: 0.3s;
}

.stButton > button:hover {
    border: 1px solid #22d3ee;
    box-shadow: 0 0 15px #7c3aed;
    transform: translateY(-2px);
}

/* Chat messages */
div[data-testid="stChatMessage"] {
    border-radius: 18px;
    padding: 15px;
    margin-bottom: 15px;
    border: 1px solid rgba(168, 85, 247, 0.3);
    background: rgba(39, 22, 65, 0.8);
    box-shadow: 0 0 12px rgba(124, 58, 237, 0.12);
}

div[data-testid="stChatMessage"] p {
    color: #ffffff !important;
}

/* Chat input outer box */
div[data-testid="stChatInput"] {
    background: linear-gradient(135deg, #211039, #32145c) !important;
    border: 1px solid #9b5cff !important;
    border-radius: 20px !important;
    box-shadow: 0 0 12px rgba(155, 92, 255, 0.25) !important;
}

/* Chat input inner wrappers */
div[data-testid="stChatInput"] > div,
div[data-testid="stChatInput"] form,
div[data-testid="stChatInput"] form > div {
    background: transparent !important;
}

/* Keep typed message WHITE */
div[data-testid="stChatInput"] textarea {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    caret-color: #00eaff !important;
    background: transparent !important;
}

/* Placeholder */
div[data-testid="stChatInput"] textarea::placeholder {
    color: #c7b5e8 !important;
    opacity: 1 !important;
}

/* Input focus */
div[data-testid="stChatInput"]:focus-within {
    border: 1px solid #22d3ee !important;
    box-shadow: 0 0 18px rgba(34, 211, 238, 0.35) !important;
}

/* Send button */
div[data-testid="stChatInput"] button {
    background: linear-gradient(135deg, #7c3aed, #4c1d95) !important;
    border-radius: 12px !important;
    color: white !important;
}

div[data-testid="stChatInput"] button:hover {
    background: linear-gradient(135deg, #0891b2, #6d28d9) !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #8b7aa8;
    font-size: 12px;
    margin-top: 35px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.markdown("## 🐉 ZenixAI")

    st.caption("Your intelligent calculation assistant")

    if st.button("＋ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.markdown("### 🕘 Recent Calculations")

    if st.session_state.history:
        for item in reversed(st.session_state.history[-8:]):
            st.caption("• " + item)
    else:
        st.caption("No calculations yet.")

    st.divider()

    st.markdown("### ⚙️ Model Information")
    st.markdown("**Model:** Qwen 2.5 – 7B")
    st.markdown("**Engine:** Ollama")
    st.markdown("**Mode:** Local AI")

    st.success("AI Model Ready")


# ---------------- MAIN HEADER ----------------
st.markdown(
    '<div class="main-title">ZenixAI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your Smart Agentic AI Calculator</div>',
    unsafe_allow_html=True
)


# ---------------- DRAGON IMAGE ----------------
if not st.session_state.messages:

    with st.container(horizontal_alignment="center"):
        if DRAGON_PATH.exists():
            st.image(str(DRAGON_PATH), width=210)
        else:
            st.markdown("## 🐉")

    st.markdown(
        '<div class="welcome-title">Hi! How can I help you today?</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="welcome-subtitle">Ask me anything involving calculations.</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="status-pill">✦ Powered by Qwen 2.5 · Local AI</div>',
        unsafe_allow_html=True
    )

    st.markdown("### ✨ Try asking")

    col1, col2 = st.columns(2)

    suggestions = [
        "What is 125 + 275?",
        "Calculate 24 × 16",
        "What is 500 - 175?",
        "Divide 144 by 12"
    ]

    for i, suggestion in enumerate(suggestions):
        with [col1, col2][i % 2]:
            if st.button(suggestion, use_container_width=True):
                st.session_state.pending_prompt = suggestion
                st.rerun()


# ---------------- DISPLAY CHAT HISTORY ----------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ---------------- CHAT INPUT ----------------
pending_prompt = st.session_state.pop("pending_prompt", None)

user_input = st.chat_input("Message ZenixAI...")

if pending_prompt:
    user_input = pending_prompt

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("🐉 ZenixAI is thinking..."):
            try:
                response = ask_calculator(user_input)
                st.markdown(response)

            except Exception as e:
                response = f"Sorry, something went wrong: {e}"
                st.error(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.session_state.history.append(user_input)

    st.rerun()


# ---------------- FOOTER ----------------
st.markdown(
    '<div class="footer">Made with 💜 using Python · LangChain · Ollama</div>',
    unsafe_allow_html=True
)
