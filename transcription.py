import os
from google import genai

MIME_TYPES = {".mp3": "audio/mp3", ".wav": "audio/wav", ".m4a": "audio/m4a"}

def convert_audio_to_text(audio_path):
    client = genai.Client()  # reads GEMINI_API_KEY
    ext = os.path.splitext(audio_path)[1].lower()
    audio = client.files.upload(file=audio_path, config={"mime_type": MIME_TYPES[ext]})
    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=[
                "Transcribe this audio word for word. Return only the transcript. "
                "If there is no speech, return nothing.",
                audio,
            ],
        )
    finally:
        client.files.delete(name=audio.name)
    return (response.text or "").strip()