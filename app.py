
# import json
# import streamlit as st

# from config.settings import (
#     APP_TITLE,
#     GEMINI_MODEL,
#     MAX_VIDEO_SIZE_MB
# )

# from modules.input_manager import (
#     validate_video_upload,
#     validate_video_url,
#     validate_transcript,
#     save_uploaded_file
# )

# from modules.vtt_parser import (
#     parse_vtt,
#     get_transcript_statistics,
#     build_transcript_text
# )

# from modules.transcript_analyzer import analyze_transcript

# from services.gemini_service import test_gemini_connection
# from modules.scoring_engine import calculate_overall_score


# # =====================================================
# # PAGE CONFIGURATION
# # =====================================================

# st.set_page_config(
#     page_title=APP_TITLE,
#     page_icon="🎓",
#     layout="wide"
# )


# # =====================================================
# # PAGE HEADER
# # =====================================================

# st.title("🎓 Online Class Quality Evaluator")

# st.markdown(
#     """
#     Upload a recorded online class and its corresponding
#     VTT transcript.

#     The application analyses teaching quality using
#     consistent evaluation criteria.
#     """
# )

# st.divider()


# # =====================================================
# # VIDEO INPUT
# # =====================================================

# st.subheader("1. Class Recording")

# video_method = st.radio(
#     "Choose video input method",
#     ["Upload Video", "Video Link"],
#     horizontal=True
# )

# uploaded_video = None
# video_url = None

# if video_method == "Upload Video":

#     uploaded_video = st.file_uploader(
#         "Upload class recording",
#         type=["mp4", "mov", "avi", "mkv", "webm"],
#         help=f"Maximum size: {MAX_VIDEO_SIZE_MB} MB"
#     )

# else:

#     video_url = st.text_input(
#         "Enter video URL",
#         placeholder="https://example.com/class-recording.mp4"
#     )


# st.divider()


# # =====================================================
# # TRANSCRIPT INPUT
# # =====================================================

# st.subheader("2. Class Transcript")

# uploaded_transcript = st.file_uploader(
#     "Upload VTT transcript",
#     type=["vtt"],
#     help="Upload the transcript corresponding to the class recording."
# )


# st.divider()


# # =====================================================
# # GEMINI CONFIGURATION
# # =====================================================

# st.subheader("3. AI Configuration")

# col1, col2 = st.columns(2)

# with col1:

#     st.info(
#         f"AI Provider: Google Gemini\n\n"
#         f"Model: {GEMINI_MODEL}"
#     )

# with col2:

#     if st.button(
#         "Test Gemini Connection",
#         use_container_width=True
#     ):

#         with st.spinner("Connecting to Gemini..."):

#             result = test_gemini_connection()

#         if result["success"]:

#             st.success(
#                 f"Connection successful: {result['message']}"
#             )

#         else:

#             st.error(
#                 f"Gemini connection failed: {result['message']}"
#             )


# st.divider()


# # =====================================================
# # INPUT VALIDATION AND TRANSCRIPT PARSING
# # =====================================================

# st.subheader("4. Prepare Class Evaluation")

# if st.button(
#     "Validate and Parse Inputs",
#     type="primary",
#     use_container_width=True
# ):

#     errors = []

#     # Validate video.

#     if video_method == "Upload Video":

#         valid_video, video_message = validate_video_upload(
#             uploaded_video
#         )

#         if not valid_video:
#             errors.append(video_message)

#     else:

#         valid_video, video_message = validate_video_url(
#             video_url
#         )

#         if not valid_video:
#             errors.append(video_message)

#     # Validate transcript.

#     valid_transcript, transcript_message = validate_transcript(
#         uploaded_transcript
#     )

#     if not valid_transcript:
#         errors.append(transcript_message)

#     # Display validation errors.

#     if errors:

#         for error in errors:
#             st.error(error)

#     else:

#         try:

#             with st.spinner(
#                 "Preparing files and parsing transcript..."
#             ):

#                 # Save video or retain URL.

#                 if video_method == "Upload Video":

#                     video_path = save_uploaded_file(
#                         uploaded_video
#                     )

#                     st.session_state["video_path"] = str(
#                         video_path
#                     )

#                     st.session_state.pop("video_url", None)

#                 else:

#                     st.session_state["video_url"] = (
#                         video_url.strip()
#                     )

#                     st.session_state.pop("video_path", None)

#                 # Save transcript.

#                 transcript_path = save_uploaded_file(
#                     uploaded_transcript
#                 )

#                 st.session_state["transcript_path"] = str(
#                     transcript_path
#                 )

#                 # Parse VTT.

#                 parsed_transcript = parse_vtt(
#                     transcript_path
#                 )

#                 # Calculate statistics.

#                 statistics = get_transcript_statistics(
#                     parsed_transcript
#                 )

#                 # Build timestamped transcript.

#                 transcript_text = build_transcript_text(
#                     parsed_transcript
#                 )

#                 # Store data for future analysis.

#                 st.session_state["parsed_transcript"] = (
#                     parsed_transcript
#                 )

#                 st.session_state["transcript_statistics"] = (
#                     statistics
#                 )

#                 st.session_state["transcript_text"] = (
#                     transcript_text
#                 )

#                 st.session_state["inputs_validated"] = True

#                 # Clear previous evaluation when new input is loaded.

#                 st.session_state.pop(
#                     "transcript_evaluation",
#                     None
#                 )

#             st.success(
#                 "Video and transcript validated successfully!"
#             )

#         except Exception as error:

#             st.session_state["inputs_validated"] = False

#             st.error(
#                 f"Unable to prepare class inputs: {error}"
#             )


# # =====================================================
# # TRANSCRIPT RESULTS
# # =====================================================

# if st.session_state.get("parsed_transcript"):

#     st.divider()

#     st.subheader("5. Transcript Analysis")

#     statistics = st.session_state["transcript_statistics"]

#     col1, col2, col3 = st.columns(3)

#     with col1:

#         st.metric(
#             "Total Captions",
#             statistics["total_captions"]
#         )

#     with col2:

#         st.metric(
#             "Total Words",
#             statistics["total_words"]
#         )

#     with col3:

#         st.metric(
#             "Transcript Duration",
#             f'{statistics["duration_minutes"]} min'
#         )

#     st.subheader("Timestamped Transcript Preview")

#     transcript = st.session_state["parsed_transcript"]

#     preview_count = min(20, len(transcript))

#     for caption in transcript[:preview_count]:

#         with st.container(border=True):

#             st.caption(
#                 f'{caption["start"]} → {caption["end"]}'
#             )

#             st.write(caption["text"])

#     if len(transcript) > preview_count:

#         st.info(
#             f"Showing the first {preview_count} captions "
#             f"out of {len(transcript)}."
#         )

#     with st.expander("View complete parsed transcript"):

#         st.text_area(
#             "Timestamped transcript",
#             value=st.session_state["transcript_text"],
#             height=350,
#             disabled=True
#         )

#     st.download_button(
#         "Download Parsed Transcript",
#         data=st.session_state["transcript_text"],
#         file_name="parsed_transcript.txt",
#         mime="text/plain"
#     )


# # =====================================================
# # GEMINI TRANSCRIPT EVALUATION
# # =====================================================

# if st.session_state.get("inputs_validated"):

#     st.divider()

#     st.subheader("6. Gemini Transcript Evaluation")

#     st.write(
#         """
#         Gemini will analyse the transcript to identify teaching
#         strengths, weaknesses, interaction patterns and evidence.
#         """
#     )

#     if st.button(
#         "Evaluate Transcript with Gemini",
#         type="primary",
#         use_container_width=True
#     ):

#         try:

#             with st.spinner(
#                 "Gemini is analysing the class transcript..."
#             ):

#                 evaluation_model = analyze_transcript(
#                 st.session_state["transcript_text"]
#             )

#             # Convert the Pydantic model into a dictionary.
#             evaluation = evaluation_model.model_dump()

#             st.session_state["transcript_evaluation"] = evaluation

#             st.success(
#                 "Transcript evaluation completed successfully!"
#             )

#         except Exception as error:

#             st.error(
#                 f"Transcript evaluation failed: {error}"
#             )


# # =====================================================
# # DISPLAY GEMINI EVALUATION
# # =====================================================

# evaluation = st.session_state.get(
#     "transcript_evaluation"
# )

# scoring_result = None

# if evaluation:
#     with st.expander("Debug: Gemini Evaluation Data"):
#         for criterion in evaluation.get("criteria", []):
#             st.write({
#                 "criterion": criterion.get("criterion"),
#                 "score": criterion.get("score"),
#                 "status": criterion.get("status"),
#                 "evidence_count": len(criterion.get("evidence", []))
#             })

#     scoring_result = calculate_overall_score(evaluation)

#     st.session_state["scoring_result"] = scoring_result
# if evaluation:

#     st.divider()

#     st.subheader("7. Evaluation Results")
#         # =============================================
#     # PROVISIONAL OVERALL RATING
#     # =============================================

#     st.markdown("### Provisional Overall Class Rating")

#     if scoring_result["rating_available"]:

#         score_col, rating_col, assessed_col = st.columns(3)

#         with score_col:

#             st.metric(
#                 "Overall Score",
#                 f'{scoring_result["overall_score"]}/10'
#             )

#         with rating_col:

#             st.metric(
#                 "Overall Rating",
#                 scoring_result["overall_rating"]
#             )

#         with assessed_col:

#             st.metric(
#                 "Criteria Assessed",
#                 f'{scoring_result["assessed_count"]}/'
#                 f'{scoring_result["total_criteria"]}'
#             )

#         st.info(
#             "This rating is provisional and based only on "
#             "transcript-assessable criteria. It is not the "
#             "final class quality rating."
#         )

#     else:

#         st.warning(
#             "An overall rating cannot be calculated because "
#             f'only {scoring_result["assessed_count"]} criteria '
#             "have sufficient evidence. At least 3 are required."
#         )

#     st.markdown("### Overall Transcript Observations")

#     st.write(evaluation["overall_summary"])

#     # Positive observations and improvements.

#     col1, col2 = st.columns(2)

#     with col1:

#         st.markdown("#### Positive Observations")

#         if evaluation["strengths"]:

#             for strength in evaluation["strengths"]:

#                 st.success(strength)

#         else:

#             st.write("No verified strengths were returned.")

#     with col2:

#         st.markdown("#### Areas for Improvement")

#         if evaluation["improvements"]:

#             for improvement in evaluation["improvements"]:

#                 st.warning(improvement)

#         else:

#             st.write("No specific improvements were returned.")

#     st.divider()

#     st.markdown("### Six Evaluation Criteria")

#     for criterion in evaluation["criteria"]:

#         with st.expander(
#             criterion["criterion"],
#             expanded=True
#         ):

#             score = criterion["score"]

#             if score is not None:

#                 st.metric(
#                     "Transcript-based Score",
#                     f"{score}/10"
#                 )

#             else:

#                 st.info(
#                     "No score available from transcript evidence."
#                 )

#             status = criterion["status"].replace(
#                 "_", " "
#             ).title()

#             st.caption(f"Evaluation Status: {status}")

#             st.write(criterion["explanation"])

#             # Verified evidence.

#             if criterion["evidence"]:

#                 st.markdown("**Verified Transcript Evidence**")

#                 for evidence in criterion["evidence"]:

#                     st.markdown(
#                         f'**{evidence["start_time"]} → '
#                         f'{evidence["end_time"]}**'
#                     )

#                     st.write(
#                         f'Quote: "{evidence["quote"]}"'
#                     )

#                     st.write(
#                         f'Observation: {evidence["observation"]}'
#                     )

#                     st.divider()

#             else:

#                 st.caption(
#                     "No verified timestamped evidence available."
#                 )
#         # =============================================
#     # SCORE BREAKDOWN
#     # =============================================

#     st.divider()

#     st.markdown("### Score Breakdown")

#     for item in scoring_result["assessed_criteria"]:

#         col1, col2 = st.columns([3, 1])

#         with col1:

#             st.write(item["criterion"])

#         with col2:

#             st.write(
#                 f'{item["score"]:.1f}/10 — {item["label"]}'
#             )

#     if scoring_result["excluded_criteria"]:

#         with st.expander("View criteria excluded from scoring"):

#             for item in scoring_result["excluded_criteria"]:

#                 st.write(
#                     f'**{item["criterion"]}:** {item["reason"]}'
#                 )
#     # Download evaluation.

#     st.divider()

#     st.download_button(
#         label="Download Gemini Evaluation (JSON)",
#         data=json.dumps(
#             evaluation,
#             indent=4,
#             ensure_ascii=False
#         ),
#         file_name="transcript_evaluation.json",
#         mime="application/json",
#         use_container_width=True
#     )

#     st.info(
#         """
#         This is a transcript-only evaluation. Audio quality,
#         camera usage and visual presentation require video
#         and audio analysis. The final class rating will be
#         calculated in a later milestone.
#         """
#     )


# # =====================================================
# # DEVELOPMENT STATUS
# # =====================================================

# st.divider()

# st.subheader("Development Status")

# st.write("**Milestone 1:** Project foundation and Streamlit interface")
# st.write("**Milestone 2:** Input handling and VTT transcript parsing")
# st.write("**Milestone 3:** Gemini-powered transcript evaluation")

# st.markdown(
#     """
#     Completed features:

#     - Video upload and link input
#     - VTT transcript upload and validation
#     - Caption and timestamp extraction
#     - Transcript statistics
#     - Timestamped transcript preview
#     - Gemini connection test
#     - Gemini transcript evaluation
#     - Six evaluation criteria
#     - Evidence verification against original captions
#     - Positive observations and improvement suggestions
#     - JSON evaluation download
#     """
# )

# st.caption(
#     "Scoring aggregation, video analysis, audio analysis "
#     "and final class rating are upcoming milestones."
# )

import json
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

from modules.vtt_parser import (
    parse_vtt,
    get_transcript_statistics,
    build_transcript_text
)

from modules.transcript_analyzer import analyze_transcript

from services.gemini_service import test_gemini_connection

from modules.scoring_engine import calculate_overall_score


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🎓",
    layout="wide"
)


# =====================================================
# PAGE HEADER
# =====================================================

st.title("🎓 Online Class Quality Evaluator")

st.markdown(
    """
    Upload a recorded online class and its corresponding
    VTT transcript.

    The application analyses teaching quality using
    consistent evaluation criteria and evidence-based AI analysis.
    """
)

st.divider()


# =====================================================
# VIDEO INPUT
# =====================================================

st.subheader("1. Class Recording")

video_method = st.radio(
    "Choose video input method",
    ["Upload Video", "Video Link"],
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


st.divider()


# =====================================================
# TRANSCRIPT INPUT
# =====================================================

st.subheader("2. Class Transcript")

uploaded_transcript = st.file_uploader(
    "Upload VTT transcript",
    type=["vtt"],
    help="Upload the transcript corresponding to the class recording."
)


st.divider()


# =====================================================
# GEMINI CONFIGURATION
# =====================================================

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


st.divider()


# =====================================================
# INPUT VALIDATION AND TRANSCRIPT PARSING
# =====================================================

st.subheader("4. Prepare Class Evaluation")

if st.button(
    "Validate and Parse Inputs",
    type="primary",
    use_container_width=True
):

    errors = []

    # Validate video.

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

    # Validate transcript.

    valid_transcript, transcript_message = validate_transcript(
        uploaded_transcript
    )

    if not valid_transcript:
        errors.append(transcript_message)

    if errors:

        for error in errors:
            st.error(error)

    else:

        try:

            with st.spinner(
                "Preparing files and parsing transcript..."
            ):

                # Save video.

                if video_method == "Upload Video":

                    video_path = save_uploaded_file(
                        uploaded_video
                    )

                    st.session_state["video_path"] = str(
                        video_path
                    )

                    st.session_state.pop("video_url", None)

                else:

                    st.session_state["video_url"] = (
                        video_url.strip()
                    )

                    st.session_state.pop("video_path", None)

                # Save transcript.

                transcript_path = save_uploaded_file(
                    uploaded_transcript
                )

                st.session_state["transcript_path"] = str(
                    transcript_path
                )

                # Parse VTT.

                parsed_transcript = parse_vtt(
                    transcript_path
                )

                # Calculate statistics.

                statistics = get_transcript_statistics(
                    parsed_transcript
                )

                # Build timestamped transcript.

                transcript_text = build_transcript_text(
                    parsed_transcript
                )

                # Store session data.

                st.session_state["parsed_transcript"] = (
                    parsed_transcript
                )

                st.session_state["transcript_statistics"] = (
                    statistics
                )

                st.session_state["transcript_text"] = (
                    transcript_text
                )

                st.session_state["inputs_validated"] = True

                # Clear previous evaluation results.

                for key in [
                    "transcript_evaluation",
                    "scoring_result"
                ]:
                    st.session_state.pop(key, None)

            st.success(
                "Video and transcript validated successfully!"
            )

        except Exception as error:

            st.session_state["inputs_validated"] = False

            st.error(
                f"Unable to prepare class inputs: {error}"
            )


# =====================================================
# TRANSCRIPT RESULTS
# =====================================================

if st.session_state.get("parsed_transcript"):

    st.divider()

    st.subheader("5. Transcript Analysis")

    statistics = st.session_state["transcript_statistics"]

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Total Captions",
            statistics["total_captions"]
        )

    with col2:

        st.metric(
            "Total Words",
            statistics["total_words"]
        )

    with col3:

        st.metric(
            "Transcript Duration",
            f'{statistics["duration_minutes"]} min'
        )

    st.subheader("Timestamped Transcript Preview")

    transcript = st.session_state["parsed_transcript"]

    preview_count = min(20, len(transcript))

    for caption in transcript[:preview_count]:

        with st.container(border=True):

            st.caption(
                f'{caption["start"]} → {caption["end"]}'
            )

            st.write(caption["text"])

    if len(transcript) > preview_count:

        st.info(
            f"Showing the first {preview_count} captions "
            f"out of {len(transcript)}."
        )

    with st.expander("View complete parsed transcript"):

        st.text_area(
            "Timestamped transcript",
            value=st.session_state["transcript_text"],
            height=350,
            disabled=True
        )

    st.download_button(
        "Download Parsed Transcript",
        data=st.session_state["transcript_text"],
        file_name="parsed_transcript.txt",
        mime="text/plain"
    )


# =====================================================
# GEMINI TRANSCRIPT EVALUATION
# =====================================================

if st.session_state.get("inputs_validated"):

    st.divider()

    st.subheader("6. Gemini Transcript Evaluation")

    st.write(
        """
        Gemini analyses the transcript to identify teaching
        strengths, weaknesses, interaction patterns and
        timestamped supporting evidence.
        """
    )

    if st.button(
        "Evaluate Transcript with Gemini",
        type="primary",
        use_container_width=True
    ):

        try:

            with st.spinner(
                "Gemini is analysing the class transcript..."
            ):

                evaluation_model = analyze_transcript(
                    st.session_state["transcript_text"]
                )

                # Convert Pydantic model into dictionary.

                evaluation = evaluation_model.model_dump()

                # Store evaluation.

                st.session_state["transcript_evaluation"] = (
                    evaluation
                )

                # Calculate overall score.

                scoring_result = calculate_overall_score(
                    evaluation
                )

                st.session_state["scoring_result"] = (
                    scoring_result
                )

            st.success(
                "Transcript evaluation completed successfully!"
            )

        except Exception as error:

            st.error(
                f"Transcript evaluation failed: {error}"
            )


# =====================================================
# DISPLAY EVALUATION RESULTS
# =====================================================

evaluation = st.session_state.get(
    "transcript_evaluation"
)

if evaluation:

    # Calculate score from current evaluation.

    scoring_result = calculate_overall_score(evaluation)

    st.session_state["scoring_result"] = scoring_result

    st.divider()

    st.subheader("7. Evaluation Results")


    # =================================================
    # DEBUG INFORMATION
    # =================================================

    with st.expander(
        "Debug: Gemini Evaluation Data",
        expanded=False
    ):

        for index, criterion in enumerate(
            evaluation.get("criteria", []),
            start=1
        ):

            st.markdown(
                f"**{index}. {criterion.get('criterion')}**"
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                st.write(
                    f"Score: {criterion.get('score')}"
                )

            with col2:

                st.write(
                    f"Status: {criterion.get('status')}"
                )

            with col3:

                st.write(
                    f"Evidence: {len(criterion.get('evidence') or [])}"
                )

            st.write(
                criterion.get("explanation", "")
            )

            for item in criterion.get("evidence") or []:

                st.caption(
                    f'{item["start_time"]} → {item["end_time"]}'
                )

                st.write(
                    f'Quote: {item["quote"]}'
                )

            st.divider()


    # =================================================
    # PROVISIONAL OVERALL CLASS RATING
    # =================================================

    st.markdown("### Provisional Overall Class Rating")

    score_col, rating_col, assessed_col = st.columns(3)

    with score_col:

        if scoring_result["rating_available"]:

            st.metric(
                "Overall Score",
                f'{scoring_result["overall_score"]}/10'
            )

        else:

            st.metric(
                "Overall Score",
                "Not Available"
            )

    with rating_col:

        if scoring_result["rating_available"]:

            st.metric(
                "Overall Rating",
                scoring_result["overall_rating"]
            )

        else:

            st.metric(
                "Overall Rating",
                "Pending Evidence"
            )

    with assessed_col:

        st.metric(
            "Criteria Assessed",
            f'{scoring_result["assessed_count"]}/'
            f'{scoring_result["total_criteria"]}'
        )


    # Display rating status.

    if scoring_result["rating_available"]:

        st.success(
            "Overall transcript evaluation completed successfully."
        )

        st.info(
            "This rating is provisional and based only on "
            "transcript-assessable criteria. It is not the "
            "final class quality rating."
        )

    else:

        st.warning(
            f"An overall rating cannot be calculated because "
            f"only {scoring_result['assessed_count']} criteria "
            f"have sufficient evidence. At least "
            f"{scoring_result['minimum_required']} are required."
        )

        st.write("#### Criteria excluded from overall scoring")

        for item in scoring_result["excluded_criteria"]:

            st.caption(
                f"**{item['criterion']}** — {item['reason']}"
            )


    # =================================================
    # OVERALL TRANSCRIPT OBSERVATIONS
    # =================================================

    st.divider()

    st.markdown("### Overall Transcript Observations")

    st.write(
        evaluation.get(
            "overall_summary",
            "No overall summary available."
        )
    )


    # =================================================
    # STRENGTHS AND IMPROVEMENTS
    # =================================================

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Positive Observations")

        strengths = evaluation.get("strengths", [])

        if strengths:

            for strength in strengths:

                st.success(strength)

        else:

            st.write(
                "No verified strengths were returned."
            )

    with col2:

        st.markdown("#### Areas for Improvement")

        improvements = evaluation.get("improvements", [])

        if improvements:

            for improvement in improvements:

                st.warning(improvement)

        else:

            st.write(
                "No specific improvements were returned."
            )


    # =================================================
    # INDIVIDUAL CRITERIA
    # =================================================

    st.divider()

    st.markdown("### Six Evaluation Criteria")

    for criterion in evaluation.get("criteria", []):

        with st.expander(
            criterion["criterion"],
            expanded=True
        ):

            score = criterion.get("score")

            if score is not None:

                st.metric(
                    "Transcript-based Score",
                    f"{score}/10"
                )

            else:

                st.info(
                    "No score available from transcript evidence."
                )

            status = criterion.get(
                "status",
                "unknown"
            ).replace("_", " ").title()

            st.caption(
                f"Evaluation Status: {status}"
            )

            st.write(
                criterion.get(
                    "explanation",
                    "No explanation available."
                )
            )

            evidence_list = criterion.get("evidence") or []

            if evidence_list:

                st.markdown(
                    "**Verified Transcript Evidence**"
                )

                for evidence in evidence_list:

                    st.markdown(
                        f'**{evidence["start_time"]} → '
                        f'{evidence["end_time"]}**'
                    )

                    st.write(
                        f'Quote: "{evidence["quote"]}"'
                    )

                    st.write(
                        f'Observation: {evidence["observation"]}'
                    )

                    st.divider()

            else:

                st.caption(
                    "No verified timestamped evidence available."
                )


    # =================================================
    # SCORE BREAKDOWN
    # =================================================

    st.divider()

    st.markdown("### Score Breakdown")

    if scoring_result["assessed_criteria"]:

        for item in scoring_result["assessed_criteria"]:

            col1, col2 = st.columns([3, 1])

            with col1:

                st.write(item["criterion"])

            with col2:

                st.write(
                    f'{item["score"]:.1f}/10 — {item["label"]}'
                )

    else:

        st.info(
            "No criteria currently qualify for overall scoring."
        )


    # =================================================
    # TRANSCRIPT LIMITATIONS
    # =================================================

    limitations = evaluation.get(
        "transcript_limitations",
        []
    )

    if limitations:

        st.divider()

        with st.expander(
            "Transcript Evaluation Limitations"
        ):

            for limitation in limitations:

                st.write(f"- {limitation}")


    # =================================================
    # DOWNLOAD EVALUATION
    # =================================================

    st.divider()

    st.download_button(
        label="Download Gemini Evaluation (JSON)",
        data=json.dumps(
            evaluation,
            indent=4,
            ensure_ascii=False
        ),
        file_name="transcript_evaluation.json",
        mime="application/json",
        use_container_width=True
    )

    st.info(
        """
        This is a transcript-only evaluation.

        Audio quality, camera usage, tutor visibility,
        branded background and visual presentation require
        video and audio analysis.

        The final class quality rating will be calculated
        after integrating these additional evaluation modules.
        """
    )


# =====================================================
# DEVELOPMENT STATUS
# =====================================================

st.divider()

st.subheader("Development Status")

st.write(
    "**Milestone 1:** Project foundation and Streamlit interface"
)

st.write(
    "**Milestone 2:** Input handling and VTT transcript parsing"
)

st.write(
    "**Milestone 3:** Gemini-powered transcript evaluation"
)

st.markdown(
    """
    **Completed features:**

    - Video upload and link input
    - VTT transcript upload and validation
    - Caption and timestamp extraction
    - Transcript statistics
    - Timestamped transcript preview
    - Gemini connection test
    - Gemini transcript evaluation
    - Six evaluation criteria
    - Evidence-based evaluation
    - Positive observations and improvement suggestions
    - Individual criterion scoring
    - Provisional overall scoring
    - Excluded criteria reporting
    - JSON evaluation download

    **Upcoming features:**

    - Video frame analysis
    - Audio quality analysis
    - Visual presentation assessment
    - Final combined class quality rating
    """
)

st.caption(
    "Online Class Quality Evaluator | "
    "Powered by Google Gemini"
)
