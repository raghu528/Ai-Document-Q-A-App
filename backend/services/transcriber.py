import os
from pypdf import PdfReader

def transcribe_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return extract_pdf(file_path)

    elif ext in [".mp3", ".wav", ".mp4"]:
        return mock_transcription(file_path)

    else:
        return "Unsupported file format"

def extract_pdf(path):
    reader = PdfReader(path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text

    return text

def mock_transcription(path):
    return f"This is a mock transcription for {os.path.basename(path)}. Replace this with Whisper API for real transcription."
