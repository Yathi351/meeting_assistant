
import streamlit as st
import os

from transcription import convert_audio_to_text
from meeting_agent import analyze_meeting
from minutes_generator import create_meeting_minutes

st.set_page_config(
    page_title="AI Meeting Assistant"
)

st.title("AI Meeting Assistant")

st.write("Welcome to the Meeting Assistant Agent!")

audio = st.file_uploader(
    "Upload your meeting audio",
    type=["mp3", "wav", "m4a"]
)

if st.button("Generate Meeting Minutes", type="primary"):

    if audio is None:
        st.warning("Please upload an audio file first.")

    else:
        os.makedirs("uploads", exist_ok=True)
        os.makedirs("outputs", exist_ok=True)

        audio_path = os.path.join("uploads", audio.name)

        with open(audio_path, "wb") as f:
            f.write(audio.getbuffer())

        try:
            with st.spinner("Converting audio into text..."):
                transcript = convert_audio_to_text(audio_path)

            if not transcript or not transcript.strip():
                st.error("No speech detected in the audio.")
                st.stop()

            st.subheader("Meeting Transcript")
            st.write(transcript)

            with st.spinner("Analyzing meeting..."):
                result = analyze_meeting(transcript)

            st.subheader("Meeting Summary")
            st.write(result)

            output_path = "outputs/meeting_minutes.docx"

            create_meeting_minutes(result, output_path)

            with open(output_path, "rb") as f:
                st.download_button(
                    label="Download Meeting Minutes",
                    data=f,
                    file_name="meeting_minutes.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )

            st.success("Meeting minutes generated successfully!")

        except Exception as e:
            st.error(f"Processing failed: {e}")
