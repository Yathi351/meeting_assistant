
from docx import Document

def create_meeting_minutes(content, output_path):

    doc = Document()

    doc.add_heading("Meeting Minutes", 0)

    doc.add_paragraph(content)

    doc.save(output_path)

    return output_path
