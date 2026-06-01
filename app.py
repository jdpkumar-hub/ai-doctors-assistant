from streamlit_mic_recorder import mic_recorder
import streamlit as st
import whisper
import tempfile

# -----------------------
# Session State
# -----------------------

if "conversation" not in st.session_state:
    st.session_state.conversation = ""

# -----------------------
# Load Whisper Once
# -----------------------

@st.cache_resource
def load_model():
    return whisper.load_model("base")

model = load_model()

# -----------------------
# UI
# -----------------------

st.title("🏥 Doctor Voice AI")

col1, col2 = st.columns([3, 1])

with col2:
    if st.button("🗑 Clear"):
        st.session_state.conversation = ""
        st.rerun()

st.subheader("Choose Input Method")

tab1, tab2 = st.tabs(["Upload Audio", "Record Audio"])

# -----------------------
# Upload Audio
# -----------------------

with tab1:

    uploaded_file = st.file_uploader(
        "Upload Audio",
        type=["wav", "mp3", "m4a"]
    )

    if uploaded_file:

        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            tmp.write(uploaded_file.read())
            audio_path = tmp.name

        with st.spinner("Transcribing..."):
            result = model.transcribe(audio_path)

        st.session_state.conversation += (
            "\n" + result["text"]
        )

        st.success("Transcription Complete")

# -----------------------
# Record Audio
# -----------------------

with tab2:

    recorded_audio = mic_recorder(
        start_prompt="🎤 Start Recording",
        stop_prompt="⏹ Stop Recording",
        just_once=True,
        use_container_width=True
    )

    if recorded_audio:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".wav"
        ) as tmp:

            tmp.write(recorded_audio["bytes"])
            audio_path = tmp.name

        with st.spinner("Transcribing Recording..."):
            result = model.transcribe(audio_path)

        st.session_state.conversation += (
            "\n" + result["text"]
        )

        st.success("Recording Transcribed")

# -----------------------
# Conversation Window
# -----------------------

st.subheader("Conversation")

st.text_area(
    "Transcript",
    st.session_state.conversation,
    height=400
)

# -----------------------
# Future Features
# -----------------------

st.markdown("---")

st.button(
    "🩺 Generate SOAP Note",
    disabled=True
)

st.button(
    "👨‍⚕️ Identify Doctor / Patient",
    disabled=True
)