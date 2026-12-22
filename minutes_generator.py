from io import BytesIO

from docx import Document


def create_meeting_minutes(content):
    """Turn the minutes text into a Word file held in memory."""
    doc = Document()
    doc.add_heading("Meeting Minutes", 0)
    for line in content.splitlines():
        line = line.strip().replace("**", "")
        if not line:
            continue
        if line.startswith("#"):
            doc.add_heading(line.lstrip("# "), level=1)
        elif line.startswith(("- ", "* ")):
            doc.add_paragraph(line[2:], style="List Bullet")
        else:
            doc.add_paragraph(line)
    buffer = BytesIO()
    doc.save(buffer)
    return buffer.getvalue()
