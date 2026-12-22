
import streamlit as st
from faster_whisper import WhisperModel


# Load Whisper model only once
@st.cache_resource
def load_whisper_model():

    model = WhisperModel(
        "base",
        device="cpu",
        compute_type="int8"
    )

    return model


# Convert audio into text
def convert_audio_to_text(audio_path):

    model = load_whisper_model()

    segments, info = model.transcribe(
        audio_path,
        beam_size=5
    )

    transcript = ""

    for segment in segments:
        transcript += segment.text + " "

    return transcript.strip()
