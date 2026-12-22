
import requests

def analyze_meeting(transcript):

    prompt = f"""
    You are a professional Meeting Assistant.

    Analyze the following meeting transcript.

    Generate these sections:

    1. Meeting Summary
    2. Important Discussion Points
    3. Decisions Made
    4. Action Items
    5. Responsible Person
    6. Deadlines
    7. Pending Items

    Important rules:
    - Do not invent information.
    - If an owner is not mentioned, write Not Specified.
    - If a deadline is not mentioned, write Not Specified.
    - Clearly identify uncertain information.

    Meeting Transcript:
    {transcript}
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        },
        timeout=300
    )

    response.raise_for_status()

    return response.json()["response"]
