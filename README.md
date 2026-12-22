# AI Meeting Assistant

Upload meeting audio, get a transcript and minutes, and download them as a Word file.
Uses Streamlit, the Gemini API and python-docx.

## Run locally
    pip install -r requirements.txt
    cp .env.example .env    # then add your key
    streamlit run app.py

## Deploy on Render
Create a Blueprint from this repository (uses render.yaml) and enter GEMINI_API_KEY.

Audio and transcripts are sent to Google. Do not use confidential recordings on the free tier.
