
import streamlit as st

from config.settings import (
    APP_TITLE,
    GEMINI_MODEL,
    MAX_VIDEO_SIZE_MB
)

from modules.input_manager import (
    validate_video_upload,
    validate_video_url,
    validate_transcript,
    save_uploaded_file
)

from services.gemini_service import (
    test_gemini_connection
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# HEADER
# ==========================================

st.title("🎓 Online Class Quality Evaluator")

st.markdown(
    """
    Upload a recorded online class and its VTT transcript.

    The application will eventually evaluate teaching quality
    using six consistent evaluation criteria.
    """
)

st.divider()


# ==========================================
# VIDEO INPUT
# ==========================================

st.subheader("1. Class Recording")

video_method = st.radio(
    "Choose video input method",
    [
        "Upload Video",
        "Video Link"
    ],
    horizontal=True
)

uploaded_video = None
video_url = None

if video_method == "Upload Video":

    uploaded_video = st.file_uploader(
        "Upload class recording",
        type=["mp4", "mov", "avi", "mkv", "webm"],
        help=f"Maximum size: {MAX_VIDEO_SIZE_MB} MB"
    )

else:

    video_url = st.text_input(
        "Enter video URL",
        placeholder="https://example.com/class-recording.mp4"
    )


# ==========================================
# TRANSCRIPT INPUT
# ==========================================

st.divider()

st.subheader("2. Class Transcript")

uploaded_transcript = st.file_uploader(
    "Upload VTT transcript",
    type=["vtt"],
    help="Upload the transcript corresponding to the class recording."
)


# ==========================================
# GEMINI CONNECTION TEST
# ==========================================

st.divider()

st.subheader("3. AI Configuration")

col1, col2 = st.columns(2)

with col1:

    st.info(
        f"AI Provider: Google Gemini\n\n"
        f"Model: {GEMINI_MODEL}"
    )

with col2:

    if st.button(
        "Test Gemini Connection",
        use_container_width=True
    ):

        with st.spinner("Connecting to Gemini..."):

            result = test_gemini_connection()

        if result["success"]:

            st.success(
                f"Connection successful: {result['message']}"
            )

        else:

            st.error(
                f"Gemini connection failed: {result['message']}"
            )


# ==========================================
# VALIDATE AND PREPARE INPUTS
# ==========================================

st.divider()

st.subheader("4. Prepare Class Evaluation")

if st.button(
    "Validate Class Inputs",
    type="primary",
    use_container_width=True
):

    errors = []

    # Validate video

    if video_method == "Upload Video":

        valid_video, video_message = validate_video_upload(
            uploaded_video
        )

        if not valid_video:
            errors.append(video_message)

    else:

        valid_video, video_message = validate_video_url(
            video_url
        )

        if not valid_video:
            errors.append(video_message)

    # Validate transcript

    valid_transcript, transcript_message = validate_transcript(
        uploaded_transcript
    )

    if not valid_transcript:
        errors.append(transcript_message)

    # Display errors

    if errors:

        for error in errors:
            st.error(error)

    else:

        try:

            with st.spinner("Preparing uploaded files..."):

                # Save video if uploaded
                if video_method == "Upload Video":

                    video_path = save_uploaded_file(
                        uploaded_video
                    )

                    st.session_state["video_path"] = str(video_path)

                else:

                    st.session_state["video_url"] = video_url.strip()

                # Save transcript
                transcript_path = save_uploaded_file(
                    uploaded_transcript
                )

                st.session_state["transcript_path"] = str(
                    transcript_path
                )

                st.session_state["inputs_validated"] = True

            st.success(
                "Inputs validated successfully!"
            )

            st.write("Video input:", video_method)

            st.write(
                "Transcript:",
                uploaded_transcript.name
            )

            st.info(
                "Input preparation is complete. "
                "Transcript analysis will be implemented "
                "in the next milestones."
            )

        except Exception as error:

            st.error(
                f"Unable to prepare files: {error}"
            )


# ==========================================
# CURRENT DEVELOPMENT STATUS
# ==========================================

st.divider()

st.subheader("Development Status")

st.write("**Milestone 1:** Application foundation")

st.write("Completed in this version:")

st.markdown(
    """
    - Streamlit interface
    - Video upload and link input
    - VTT upload
    - Input validation
    - Gemini API connection test
    """
)

st.caption(
    "AI transcript evaluation and scoring are not yet enabled."
)
