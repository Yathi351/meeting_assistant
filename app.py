import os
import tempfile

import streamlit as st
from dotenv import load_dotenv

from gemini_service import analyze, transcribe
from minutes_generator import create_meeting_minutes

load_dotenv()

st.set_page_config(page_title="AI Meeting Assistant")
st.title("AI Meeting Assistant")
st.write("Upload a meeting recording to get a transcript and minutes.")

audio = st.file_uploader("Upload your meeting audio", type=["mp3", "wav", "m4a"])

if st.button("Generate Meeting Minutes", type="primary"):
    st.session_state.pop("result", None)
    if audio is None:
        st.warning("Please upload an audio file first.")
    else:
        path = None
        try:
            # A unique temp file, so two users never overwrite each other
            suffix = os.path.splitext(audio.name)[1].lower()
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                tmp.write(audio.getvalue())
                path = tmp.name
            with st.spinner("Converting audio into text..."):
                transcript = transcribe(path)
            if not transcript:
                st.error("No speech detected in the audio.")
            else:
                with st.spinner("Analyzing meeting..."):
                    minutes = analyze(transcript)
                st.session_state.result = (transcript, minutes, create_meeting_minutes(minutes))
        except Exception as e:
            st.error(f"Processing failed: {e}")
        finally:
            if path and os.path.exists(path):
                os.remove(path)

# Kept in session state so results stay visible after downloading
if "result" in st.session_state:
    transcript, minutes, document = st.session_state.result
    with st.expander("Meeting Transcript"):
        st.write(transcript)
    st.markdown(minutes)
    st.download_button(
        "Download Meeting Minutes",
        data=document,
        file_name="meeting_minutes.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )
