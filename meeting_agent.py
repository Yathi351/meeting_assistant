
from google import genai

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

    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
    )
    return response.text
