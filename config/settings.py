
import os
from pathlib import Path

from dotenv import load_dotenv

# Project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

APP_TITLE = os.getenv(
    "APP_TITLE",
    "Online Class Quality Evaluator"
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.8-flash"
)

MAX_VIDEO_SIZE_MB = int(
    os.getenv("MAX_VIDEO_SIZE_MB", "500")
)

UPLOAD_DIR = BASE_DIR / "uploads"
OUTPUT_DIR = BASE_DIR / "outputs"

UPLOAD_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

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
