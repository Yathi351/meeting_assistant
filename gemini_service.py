import os
import time

from google import genai

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
MIME_TYPES = {".mp3": "audio/mp3", ".wav": "audio/wav", ".m4a": "audio/m4a"}

PROMPT = """You are a professional meeting assistant.
Write minutes from the transcript below using these headings, each starting with "## ":
Meeting Summary, Important Discussion Points, Decisions Made, Action Items, Pending Items.
Under Action Items, write one bullet per task: task | owner | deadline.
Use "- " for bullets. Do not use tables or bold text.
Do not invent information. Write "Not Specified" for a missing owner or deadline.
Clearly mark uncertain information.

Transcript:
"""


def get_client():
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("GEMINI_API_KEY is not set.")
    return genai.Client(api_key=key)


def transcribe(audio_path):
    client = get_client()
    ext = os.path.splitext(audio_path)[1].lower()
    audio = client.files.upload(file=audio_path, config={"mime_type": MIME_TYPES[ext]})
    try:
        # Wait until Gemini has finished processing the file
        for _ in range(60):
            if not (audio.state and audio.state.name == "PROCESSING"):
                break
            time.sleep(2)
            audio = client.files.get(name=audio.name)
        if audio.state and audio.state.name != "ACTIVE":
            raise RuntimeError("Gemini could not process this audio file.")
        response = client.models.generate_content(
            model=MODEL,
            contents=[
                "Transcribe this audio word for word. Return only the transcript. "
                "If there is no speech, return exactly NO_SPEECH.",
                audio,
            ],
        )
    finally:
        client.files.delete(name=audio.name)
    text = (response.text or "").strip()
    return "" if text == "NO_SPEECH" else text


def analyze(transcript):
    response = get_client().models.generate_content(model=MODEL, contents=PROMPT + transcript)
    if not response.text:
        raise RuntimeError("Gemini returned an empty analysis. Please try again.")
    return response.text.strip()
