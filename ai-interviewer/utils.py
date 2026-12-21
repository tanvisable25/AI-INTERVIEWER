# Small helpers shared by the AI Interviewer app.
import os

from dotenv import load_dotenv
from pypdf import PdfReader
import streamlit as st


load_dotenv()


# Find an API key in the environment or in Streamlit secrets.
def get_key(name):
    value = os.getenv(name)
    if value:
        return value
    try:
        value = st.secrets[name]
    except Exception:
        value = None
    if not value:
        raise Exception(f"A required API key is missing. Open your .env file, add {name}, and restart the app.")
    return value


# Read resume text from an uploaded PDF and validate the extracted text.
def read_resume(uploaded_file):
    if not uploaded_file or not uploaded_file.name.lower().endswith(".pdf"):
        raise Exception("That file is not a PDF. Please upload your resume as a .pdf file.")
    try:
        reader = PdfReader(uploaded_file)
        if reader.is_encrypted:
            raise Exception("That PDF is encrypted.")
        pages = []
        for page in reader.pages:
            pages.append(page.extract_text() or "")
        text = "\n\n".join(pages).strip()
    except Exception:
        raise Exception("I couldn't open this PDF. It may be damaged or password-protected. Please try another file.")
    if len(text) < 100:
        raise Exception("I couldn't find any text in this PDF. It may be a scanned picture. Please upload a PDF where you can select and copy the text.")
    return text[:6000]


# Flatten text into a clean, bounded one-line value.
def clean_one_line(text, max_length):
    if text is None:
        return ""
    clean = " ".join(str(text).replace("\r", " ").replace("\n", " ").split())
    return clean[:max_length].strip()
