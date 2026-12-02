
import uuid
from pathlib import Path
from urllib.parse import urlparse

from config.settings import (
    UPLOAD_DIR,
    MAX_VIDEO_SIZE_MB,
    VIDEO_EXTENSIONS
)


def validate_video_upload(uploaded_file):

    if uploaded_file is None:
        return False, "Please upload a video."

    extension = Path(uploaded_file.name).suffix.lower().lstrip(".")

    if extension not in VIDEO_EXTENSIONS:
        return False, "Unsupported video format."

    max_size = MAX_VIDEO_SIZE_MB * 1024 * 1024

    if uploaded_file.size > max_size:
        return False, f"Video exceeds {MAX_VIDEO_SIZE_MB} MB."

    return True, "Video upload is valid."


def validate_video_url(video_url):

    if not video_url:
        return False, "Please enter a video URL."

    try:
        parsed = urlparse(video_url.strip())

        if parsed.scheme not in ("http", "https"):
            return False, "Only HTTP and HTTPS links are supported."

        if not parsed.netloc:
            return False, "Invalid video URL."

        return True, "Video URL format is valid."

    except Exception:
        return False, "Invalid video URL."


def validate_transcript(uploaded_file):

    if uploaded_file is None:
        return False, "Please upload a VTT transcript."

    extension = Path(uploaded_file.name).suffix.lower()

    if extension != ".vtt":
        return False, "Only .vtt transcript files are supported."

    if uploaded_file.size == 0:
        return False, "Transcript file is empty."

    return True, "Transcript upload is valid."


def save_uploaded_file(uploaded_file, folder=None):

    target_folder = folder or UPLOAD_DIR

    target_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    extension = Path(uploaded_file.name).suffix.lower()

    filename = f"{uuid.uuid4().hex}{extension}"

    file_path = target_folder / filename

    uploaded_file.seek(0)

    with open(file_path, "wb") as file:
        file.write(uploaded_file.getvalue())

    return file_path
