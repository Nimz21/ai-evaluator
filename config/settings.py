
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv


# =====================================================
# PROJECT CONFIGURATION
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

# Load local environment variables
load_dotenv(BASE_DIR / ".env")


# =====================================================
# GEMINI API CONFIGURATION
# =====================================================

def get_gemini_api_key():
    """
    Read API key from Streamlit Cloud Secrets first.
    Fall back to local .env configuration.
    """

    try:
        api_key = st.secrets.get("GEMINI_API_KEY")

        if api_key:
            return str(api_key).strip()

    except Exception:
        pass

    return os.getenv("GEMINI_API_KEY", "").strip()


GEMINI_API_KEY = get_gemini_api_key()

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.8-flash"
)


# =====================================================
# APPLICATION SETTINGS
# =====================================================

APP_TITLE = os.getenv(
    "APP_TITLE",
    "Online Class Quality Evaluator"
)

MAX_VIDEO_SIZE_MB = int(
    os.getenv("MAX_VIDEO_SIZE_MB", "500")
)


# =====================================================
# PROJECT DIRECTORIES
# =====================================================

UPLOAD_DIR = BASE_DIR / "uploads"
OUTPUT_DIR = BASE_DIR / "outputs"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# =====================================================
# SUPPORTED FILE FORMATS
# =====================================================

VIDEO_EXTENSIONS = [
    "mp4",
    "mov",
    "avi",
    "mkv",
    "webm"
]

TRANSCRIPT_EXTENSION = "vtt"


# =====================================================
# TRANSCRIPT EVALUATION CRITERIA
# =====================================================

EVALUATION_CRITERIA = [

    "Opening and Rapport",

    "Individual Student Interaction",

    "Inclusive Student Participation",

    "Teaching Clarity and Understanding",

    "Learning Support and Homework",

    "Class Conclusion"

]


# =====================================================
# VIDEO EVALUATION CRITERIA
# =====================================================

VIDEO_EVALUATION_CRITERIA = [

    "8x8 Branded Background",

    "Tutor Face Visibility",

    "Camera Continuity",

    "Lighting and Video Quality",

    "Visual Teaching Materials"

]


# =====================================================
# AUDIO EVALUATION CRITERIA
# =====================================================

AUDIO_EVALUATION_CRITERIA = [

    "Voice Clarity",

    "Volume Consistency",

    "Background Noise",

    "Echo and Audio Distortion",

    "Tutor Vocal Energy"

]
