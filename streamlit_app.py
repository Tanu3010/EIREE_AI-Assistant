import os
import hashlib
from eiree_web_voice import EireeWebVoice, EireeWebSpeech
from pathlib import Path
import base64
import streamlit as st
from eiree_backend import EireeBackend
from eiree_web_actions import EireeWebActions
import json
from urllib.parse import quote_plus
import streamlit.components.v1 as components
import webbrowser


# ==========================================
# PAGE CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
LOGO = BASE_DIR / "assets" / "eiree_logo.png"

st.set_page_config(
    page_title="EIREE - Intelligent AI Assistant",
    page_icon=str(LOGO) if LOGO.exists() else "🎙️",
    layout="centered"
)

# ==========================================
# MACHINE LEARNING BACKEND
# ==========================================

@st.cache_resource
def load_backend():
    return EireeBackend()

backend = load_backend()
actions = EireeWebActions()
speech = EireeWebSpeech()

@st.cache_resource
def load_voice():
    return EireeWebVoice()

# ==========================================
# SESSION MANAGEMENT
# ==========================================

WELCOME = "Hello! I am EIREE, your intelligent AI voice assistant. How may I assist you today?"
GOODBYE = "Thank you for using EIREE. Have a wonderful day!"

def queue_speech(text):

    st.session_state.pending_audio = None
    st.session_state.speech_error = None

    if not st.session_state.get("voice_enabled", True):
        return

    fixed_audio = {
        WELCOME: BASE_DIR / "assets" / "welcome.mp3",
        GOODBYE: BASE_DIR / "assets" / "goodbye.mp3",
        "Welcome back! How may I assist you?":
            BASE_DIR / "assets" / "welcome_back.mp3"
    }

    try:
        audio_path = fixed_audio.get(text)

        if audio_path and audio_path.exists():
            st.session_state.pending_audio = audio_path.read_bytes()

        else:
            st.session_state.pending_audio = speech.speak(text)

    except Exception as error:
        st.session_state.speech_error = (
            "Voice response is temporarily unavailable."
        )
        print("Speech error:", error)

def reset_session():
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! I am EIREE, your intelligent "
                "AI voice assistant. How may I assist you today?"
            )
        }
    ]

    st.session_state.session_active = True
    st.session_state.last_audio_id = None
    st.session_state.pending_audio = None
    st.session_state.speech_error = None
    st.session_state.pending_url = None
    st.session_state.welcome_pending = True
    st.session_state.audio_generation = st.session_state.get("audio_generation", 0) + 1

if "messages" not in st.session_state:
    reset_session()

for key, value in {"voice_enabled": True, "pending_audio": None, "speech_error": None, "pending_url": None, "welcome_pending": False}.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ==========================================
# THEME CONFIGURATION
# ==========================================

_, theme_column = st.columns([3, 1])

with theme_column:
    theme = st.radio(
        "Appearance",
        ["Light", "Dark"],
        index=1,
        horizontal=True,
        label_visibility="collapsed"
    )

dark = theme == "Dark"

background = "#100D1C" if dark else "#F5F3FF"
panel = "#1D1830" if dark else "#FFFFFF"
accent = "#C4B5FD" if dark else "#6D28D9"
text = "#F5F3FF" if dark else "#24183D"
muted = "#A5A0B8" if dark else "#64748B"
secondary = "#302447" if dark else "#EDE9FE"
border = "#49365D" if dark else "#DDD6FE"

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown(f"""
<style>

.stApp {{
    background-color: {background};
    color: {text};
}}

[data-testid="stHeader"] {{
    background-color: {background};
}}

.block-container {{
    max-width: 950px;
    padding-top: 4rem;
    padding-bottom: 1rem;
}}

[data-testid="stVerticalBlock"] {{
    gap: 0.6rem;
}}

[data-testid="stMarkdownContainer"] {{
    color: {text};
}}

[data-testid="stWidgetLabel"] p {{
    color: {text};
}}

[data-testid="stRadio"] label {{
    color: {text};
}}

[data-testid="stCaptionContainer"] {{
    color: {muted};
}}

.stButton > button,
[data-testid="stFormSubmitButton"] button {{
    background-color: {secondary};
    color: {text};
    border: 1px solid {border};
    border-radius: 10px;
    min-height: 36px;
    font-weight: 500;
    transition: 0.2s;
}}

.stButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {{
    background-color: #7C3AED;
    color: #FFFFFF;
    border-color: #9333EA;
}}

[data-testid="stChatMessage"] {{
    background-color: {panel};
    border-radius: 10px;
    padding: 8px;
}}

[data-testid="stVerticalBlockBorderWrapper"] {{
    border-radius: 18px;
}}

[data-testid="stTextInput"] input {{
    background-color: {panel};
    color: {text};
    border-radius: 10px;
}}

[data-testid="stTextInput"] input::placeholder {{
    color: {muted};
}}

.eiree-header {{
    text-align: center;
    margin-top: -5px;
    margin-bottom: 8px;
}}

.eiree-logo {{
    width: 75px;
    height: 75px;
    object-fit: contain;
    border-radius: 18px;
}}

.eiree-title {{
    text-align: center;
    font-size: 36px;
    font-weight: 800;
    letter-spacing: 8px;
    color: {accent};
    margin: 2px 0;
}}

.eiree-subtitle {{
    text-align: center;
    color: {muted};
    font-size: 14px;
    margin-bottom: 8px;
}}

.microphone {{
    background: linear-gradient(
        135deg, #7C3AED, #9333EA
    );
    width: 85px;
    height: 85px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 35px;
    margin: 8px auto;
    box-shadow: 0 0 22px #7C3AED55;
}}

.assistant-status {{
    text-align: center;
    color: {accent};
    font-size: 14px;
    font-weight: 600;
    margin-top: 6px;
}}

.assistant-hint {{
    text-align: center;
    color: {muted};
    font-size: 12px;
    margin-top: 5px;
}}

.section-heading {{
    color: {accent};
    font-size: 14px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 6px;
}}

.eiree-footer {{
    text-align: center;
    font-size: 11px;
    color: {muted};
    padding: 5px;
}}

</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER AND ORIGINAL LOGO
# ==========================================

logo_html = ""

if LOGO.exists():
    logo_data = base64.b64encode(
        LOGO.read_bytes()
    ).decode("utf-8")

    logo_html = (
        f'<img class="eiree-logo" '
        f'src="data:image/png;base64,{logo_data}" '
        f'alt="EIREE Logo">'
    )

st.markdown(
    f"""
    <div class="eiree-header">
        {logo_html}
        <div class="eiree-title">EIREE</div>
        <div class="eiree-subtitle">
            Your Intelligent Digital Companion
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================
# DEPLOYMENT CONFIGURATION
# ==========================================

LOCAL_MODE = os.getenv("EIREE_LOCAL_MODE", "false").lower() == "true"

# ==========================================
# COMMAND PROCESSING
# ==========================================

def open_website(command):
    text = command.lower().strip().rstrip(".!?")
    websites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "yt": "https://www.youtube.com",
        "gmail": "https://mail.google.com",
        "github": "https://github.com",
        "instagram": "https://www.instagram.com",
        "linkedin": "https://www.linkedin.com",
        "calculator": "https://www.desmos.com/scientific",
        "spotify": "https://open.spotify.com",
        "maps": "https://maps.google.com",
        "facebook": "https://www.facebook.com",
        "wikipedia": "https://www.wikipedia.org",
    }
    if text.startswith("open "):
        name = text[5:].strip()
        if name in websites:
            return name, websites[name]
    if text.startswith("search for ") and text[11:].strip():
        return "search results", "https://www.google.com/search?q=" + quote_plus(text[11:])
    if text in {"play some music", "play music"}:
        return "YouTube Music", "https://music.youtube.com/"
    return None, None


def process_command(command):

    command = command.strip()

    if not command:
        return

    if not st.session_state.session_active:
        return

    st.session_state.pending_audio = None
    st.session_state.pending_url = None
    st.session_state.welcome_pending = False
    st.session_state.speech_error = None

    st.session_state.messages.append({
        "role": "user",
        "content": command
    })

    try:

        with st.spinner("EIREE is processing..."):

            result = backend.predict_intent(command)

            intent = result["intent"]

            name, url = open_website(command)
            if url:
                st.session_state.pending_url = url
                response = f"Sure! Opening {name} for you.\n\n[Open {name}]({url})"
            else:
                response = actions.execute(intent, command)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response,
            "intent": intent
        })

    except Exception as error:

        st.session_state.messages.append({
            "role": "assistant",
            "content": (
                "Sorry, I encountered an error "
                "while processing your command."
            )
        })

        print("EIREE error:", error)
        return

    queue_speech(response.split("\n\n[", 1)[0] if st.session_state.pending_url else response)

# ==========================================
# ASSISTANT PANEL
# ==========================================

with st.container(border=True):

    mic_panel, quick_panel = st.columns(2)

    with mic_panel:

        st.markdown(
            '<div class="microphone">🎙️</div>',
            unsafe_allow_html=True
        )

        status = (
            "Ready to assist"
            if st.session_state.session_active
            else "Session ended"
        )

        st.markdown(
            f'<div class="assistant-status">'
            f'{status}</div>',
            unsafe_allow_html=True
        )

        st.toggle("Voice Response", key="voice_enabled")

        if not st.session_state.voice_enabled:
            st.session_state.pending_audio = None
            st.session_state.speech_error = None

        audio = st.audio_input(
            "Record your voice command",
            sample_rate=16000,
            key=f"voice_{st.session_state.get('audio_generation', 0)}",
            disabled=not st.session_state.session_active
        )

        if audio is not None:

            audio_bytes = audio.getvalue()

            audio_id = hashlib.sha256(
                audio_bytes
            ).hexdigest()

            if st.button(
                "Process Voice Command",
                width="stretch",
                disabled=not st.session_state.session_active
            ):

                if audio_id != st.session_state.get(
                    "last_audio_id"
                ):

                    try:
                        with st.spinner(
                            "EIREE is recognizing your speech..."
                        ):
                            voice = load_voice()

                            recognized_text = voice.transcribe(
                                audio_bytes
                            )

                        if recognized_text:

                            process_command(recognized_text)

                            st.session_state.last_audio_id = audio_id

                            st.rerun()

                        else:
                            st.warning("No speech detected.")

                    except Exception as error:
                        st.error(
                            f"Voice recognition error: {error}"
                        )

                else:
                    st.info("This recording is already processed.")

    with quick_panel:
        st.markdown('<div class="section-heading">QUICK COMMANDS</div>', unsafe_allow_html=True)
        commands = {
            "Date and Time": "What time is it?",
            "Play Music": "Play some music",
            "Search the Web": "Search for Python tutorials",
            "Tell Me a Joke": "Tell me a joke"
        }
        for label, quick_command in commands.items():
            if st.button(label, width="stretch", disabled=not st.session_state.session_active):
                process_command(quick_command)

# ==========================================
# CONVERSATION PANEL
# ==========================================

st.markdown(
    '<div class="section-heading">CONVERSATION</div>',
    unsafe_allow_html=True
)

with st.container(height=220, border=True):

    for message in st.session_state.messages:

        avatar = (
            str(LOGO)
            if message["role"] == "assistant"
            and LOGO.exists()
            else None
        )

        with st.chat_message(
            message["role"],
            avatar=avatar
        ):
            st.markdown(message["content"])

# ==========================================
# SESSION CONTROLS
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:

    if st.button(
        "Continue",
        width="stretch",
        disabled=st.session_state.session_active
    ):
        st.session_state.session_active = True
        response = "Welcome back! How may I assist you?"
        st.session_state.messages.append({"role": "assistant", "content": response})
        queue_speech(response)
        st.rerun()

with col2:

    if st.button(
        "Stop",
        width="stretch",
        disabled=not st.session_state.session_active
    ):
        st.session_state.session_active = False
        st.session_state.pending_url = None
        st.session_state.welcome_pending = False
        st.session_state.messages.append({"role": "assistant", "content": GOODBYE})
        queue_speech(GOODBYE)

        st.rerun()

with col3:

    if st.button("New Session", width="stretch"):
        reset_session()
        st.rerun()

# ==========================================
# TEXT COMMAND INPUT
# ==========================================

with st.form(
    "command_form",
    clear_on_submit=True,
    border=False
):

    input_column, send_column = st.columns([5, 1])

    with input_column:

        command = st.text_input(
            "Command",
            placeholder="Type your command here...",
            label_visibility="collapsed",
            disabled=not st.session_state.session_active
        )

    with send_column:

        submitted = st.form_submit_button(
            "Send",
            width="stretch",
            disabled=not st.session_state.session_active
        )

if submitted and command.strip():

    process_command(command)
    st.rerun()

# ==========================================
# VOICE RESPONSE PLAYBACK
# ==========================================

if st.session_state.welcome_pending:
    st.session_state.welcome_pending = False
    queue_speech(WELCOME)

if st.session_state.speech_error:

    st.warning(st.session_state.speech_error)
    st.session_state.speech_error = None

if (
    st.session_state.voice_enabled
    and st.session_state.pending_audio
):

    st.markdown(
        """
        <style>
        [data-testid="stAudio"] {
            display: none !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.audio(
        st.session_state.pending_audio,
        format="audio/mpeg",
        autoplay=True
    )

    st.session_state.pending_audio = None
# ==========================================
# AUTOMATIC WEBSITE OPENING
# ==========================================

if st.session_state.pending_url:

    url = st.session_state.pending_url
    st.session_state.pending_url = None

    try:
        if LOCAL_MODE:
            webbrowser.open_new_tab(url)

        else:
            components.html(
                f"""
                <script>
                    window.open(
                        {json.dumps(url)},
                        "_blank",
                        "noopener,noreferrer"
                    );
                </script>
                """,
                height=0,
                width=0
            )

    except Exception as error:
        print("Website navigation error:", error)
# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    '<div class="eiree-footer">'
    'EIREE | Powered by Machine Learning, '
    'Natural Language Processing and Streamlit'
    '</div>',
    unsafe_allow_html=True
)
