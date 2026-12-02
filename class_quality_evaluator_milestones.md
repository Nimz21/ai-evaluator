# Online Class Quality Evaluator --- Development Milestones

## Project overview

Build a simple AI-powered application that evaluates recorded online
classes for children. The user provides a class recording (uploaded
video or supported video link) and its corresponding WebVTT (`.vtt`)
transcript. The application analyses the available evidence and
generates a consistent, timestamped evaluation report.

### Approved technology decisions

-   **Python:** 3.15.2
-   **User interface:** Streamlit
-   **AI provider:** Google Gemini only
-   **Gemini SDK:** `google-genai`
-   **Video processing:** OpenCV and FFmpeg
-   **Transcript format:** WebVTT (`.vtt`)
-   **Configuration/secrets:** `python-dotenv` and environment variables
-   **Validation:** Pydantic where useful

> Compatibility note: Python 3.15.2 is the target environment. Check
> package support during installation. If a dependency does not yet
> support Python 3.15, document the blocker and select a compatible
> version or alternative; do not silently change the project's Python
> version.

## Evaluation criteria

Every class must use the same six criteria. Each criterion receives a
score from 0 to 10, a concise explanation, and supporting evidence where
available.

1.  **Teacher Communication** --- Clarity of explanations, language,
    instructions, and communication.
2.  **Student Engagement and Interaction** --- Questions, student
    participation, encouragement, and opportunities to respond.
3.  **Teaching Method** --- Explanation of concepts, examples, revision,
    lesson structure, and flow.
4.  **Online Classroom Management** --- Session structure, handling
    interruptions, discipline, and time management.
5.  **Audio Quality and Speaking Clarity** --- Audibility, clarity,
    noise, and consistency of the teacher's voice.
6.  **Visual Presentation and Camera Usage** --- Teacher visibility,
    camera usage, and suitability of the visual learning environment.

The overall rating must be one of **Poor, Average, Good, or Excellent**.
Define and document score-to-rating thresholds in the scoring module so
that ratings are consistent.

## Development principles

-   Keep the first version small and easy to demonstrate.
-   Use Gemini as the only AI provider. Do not add OpenAI integrations
    or other AI providers.
-   Keep transcript analysis, video processing, audio processing,
    scoring, and report generation in separate modules.
-   Do not invent observations. Every evidence-based claim must be
    supported by transcript text, a video frame, or audio analysis.
-   Include timestamps whenever the source provides them.
-   Distinguish **not observed**, **not available**, and **not
    applicable** from a negative observation.
-   Do not claim to assess camera visibility or visual presentation from
    transcript text alone.
-   Do not claim to assess audio quality from transcript text alone.
-   Keep API keys out of source code and version control.
-   Avoid databases, authentication, microservices, queues, and
    deployment infrastructure in the initial prototype unless a
    demonstrated requirement makes them necessary.

------------------------------------------------------------------------

# Milestone 1 --- Project foundation and Streamlit interface

### Goal

Create the project structure and a working single-page Streamlit
interface.

### Tasks

-   Create the approved project directories and Python modules.
-   Set up a virtual environment using Python 3.15.2.
-   Add `requirements.txt`, `.env.example`, and `.gitignore`.
-   Configure `GEMINI_API_KEY`, `GEMINI_MODEL`, and application settings
    through environment variables.
-   Build a Streamlit page with:
    -   Video upload option.
    -   Video-link input option.
    -   VTT transcript upload.
    -   Evaluate button.
    -   Clear validation and progress/status messages.
-   Add basic input validation for file type, empty inputs, and
    configured file-size limits.
-   Add a Gemini connection test using the `google-genai` SDK.

### Expected deliverables

-   Project structure created.
-   Streamlit application launches.
-   User can select a video input method and upload a VTT file.
-   Gemini API connectivity can be checked without exposing the API key.

### Acceptance checks

-   `streamlit run app.py` starts the application.
-   Missing video or transcript produces a helpful validation message.
-   `.env` is ignored by Git.
-   The configured Gemini model is read from the environment.

------------------------------------------------------------------------

# Milestone 2 --- Input handling and VTT parsing

### Goal

Validate inputs and convert the uploaded VTT transcript into structured,
timestamped cues.

### Tasks

-   Validate uploaded video formats and file sizes.
-   Support video links only where the link is accessible and the source
    permits retrieval. Do not assume every streaming or private link can
    be downloaded.
-   Parse VTT cue start time, end time, and text.
-   Preserve cue timestamps.
-   Clean formatting and safely handle blank cues, malformed cues, and
    duplicate content.
-   Prepare a normalized transcript representation for analysis.

### Expected deliverables

-   `modules/input_manager.py`
-   `modules/vtt_parser.py`
-   Parsed transcript data containing cue timestamps and text.

### Acceptance checks

-   Valid VTT files parse successfully.
-   Invalid or empty VTT files produce useful errors.
-   Timestamps remain associated with the correct transcript text.
-   The application does not silently discard transcript content.

------------------------------------------------------------------------

# Milestone 3 --- Gemini transcript evaluation

### Goal

Use Gemini to analyse the transcript against the six fixed evaluation
criteria.

### Tasks

-   Implement `services/gemini_service.py` using `google-genai`.
-   Store the evaluation instructions in `prompts/evaluation_prompt.py`.
-   Implement `modules/transcript_analyzer.py`.
-   Send the transcript and relevant timestamps to Gemini.
-   Request structured output for each criterion:
    -   Score from 0 to 10, where transcript evidence supports scoring.
    -   Short explanation.
    -   Positive observations.
    -   Improvement opportunities.
    -   Evidence quotes with start/end timestamps.
    -   Confidence or evidence availability.
-   Require the model to state when a criterion cannot be judged from
    transcript evidence.
-   Validate the response with Pydantic and handle malformed or
    incomplete model output.
-   Handle long transcripts with a documented chunking strategy that
    preserves timestamps and avoids losing context.

### Expected deliverables

-   Working Gemini transcript-analysis service.
-   Consistent structured analysis output.
-   Evidence linked to transcript timestamps.

### Acceptance checks

-   The same six criteria are evaluated for every class.
-   Evidence quotes can be traced to the supplied transcript.
-   The model does not invent student responses, visual events, or audio
    properties.
-   API errors, timeouts, and invalid responses are handled clearly.

------------------------------------------------------------------------

# Milestone 4 --- Scoring engine

### Goal

Calculate consistent category scores and the overall class rating from
validated evaluation results.

### Tasks

-   Implement `modules/scoring_engine.py`.
-   Validate that criterion scores are within the agreed range.
-   Define the overall-score calculation and rating thresholds in one
    place.
-   Decide how unavailable evidence is handled; do not automatically
    treat unavailable evidence as zero.
-   Record which criteria are fully assessed, partially assessed, or
    awaiting video/audio evidence.
-   Keep scoring logic separate from Gemini prompt logic.

### Expected deliverables

-   Six category scores where evidence is sufficient.
-   Overall score and rating where the available evidence supports a
    fair result.
-   Clear indication of evidence gaps.

### Acceptance checks

-   Scores outside 0--10 are rejected or safely handled.
-   Overall score is reproducible from the documented calculation.
-   Rating thresholds are consistent across evaluations.
-   Missing evidence is not misrepresented as poor performance.

------------------------------------------------------------------------

# Milestone 5 --- Evaluation report

### Goal

Display a useful, evidence-based report in Streamlit.

### Tasks

-   Implement `modules/report_generator.py`.
-   Display the overall rating and score.
-   Display all six criteria, scores, and explanations.
-   Show positive observations.
-   Show areas for improvement.
-   Show timestamped evidence and transcript excerpts.
-   Provide practical recommendations tied to observed issues.
-   Clearly label transcript-only findings and criteria that still
    require video/audio analysis.

### Expected deliverables

-   Complete report rendered in the Streamlit application.
-   Readable category breakdown and evidence sections.
-   Optional report download can be added if it remains straightforward.

### Acceptance checks

-   The report includes all six criteria.
-   Every timestamped example matches the parsed transcript.
-   Recommendations are specific and connected to findings.
-   Unsupported claims are not presented as observations.

------------------------------------------------------------------------

# Milestone 6 --- Video sample-frame analysis

### Goal

Add a separate visual-analysis component using representative frames
from the recording.

### Tasks

-   Implement `services/video_service.py` and
    `modules/video_analyzer.py`.
-   Use FFmpeg and/or OpenCV to inspect video metadata and extract
    sample frames.
-   Select frames at documented intervals or representative timestamps.
-   Record each frame's timestamp.
-   Assess only visual details that can reasonably be observed, such as
    whether the teacher is visible and whether the visual environment
    appears suitable.
-   If Gemini vision input is used, send selected frames through the
    same Gemini provider.
-   Include visual findings as a separate evidence source in the report.

### Expected deliverables

-   Sample frames extracted from uploaded recordings.
-   Timestamped visual observations where supported.
-   Visual-analysis status clearly shown in the report.

### Acceptance checks

-   Frame extraction works on supported video formats.
-   Frame timestamps are retained.
-   Visual claims are based on inspected frames.
-   A missing or inaccessible video does not cause fabricated visual
    findings.

------------------------------------------------------------------------

# Milestone 7 --- Audio analysis

### Goal

Add audio-specific evaluation as a separate component.

### Tasks

-   Implement `modules/audio_analyzer.py`.
-   Extract or access the audio track using FFmpeg.
-   Evaluate audibility, clipping, background noise, and speaking
    clarity using an explicitly selected audio-analysis method.
-   Keep audio-derived findings separate from transcript-derived
    findings.
-   Attach timestamps to audio observations where feasible.
-   Do not infer audio quality from the VTT transcript.

### Expected deliverables

-   Separate audio-analysis result.
-   Timestamped audio observations where supported.
-   Audio evidence incorporated into the final report.

### Acceptance checks

-   Audio extraction failures are handled.
-   Audio findings are distinguishable from transcript findings.
-   The report identifies unavailable audio evidence rather than
    guessing.

------------------------------------------------------------------------

# Milestone 8 --- End-to-end testing and demonstration readiness

### Goal

Test the complete workflow and prepare a stable prototype for
demonstration.

### Tasks

-   Test video upload and supported video-link flows.
-   Test VTT parsing with valid, empty, malformed, and long transcripts.
-   Test Gemini response validation and API failure handling.
-   Test scoring thresholds and unavailable-evidence handling.
-   Test video frame extraction and audio processing independently.
-   Test the complete upload-to-report workflow.
-   Add a small set of sample test inputs and expected behaviours.
-   Improve error messages and loading states.
-   Document setup and run instructions.

### Expected deliverables

-   Working Streamlit prototype.
-   Test results and known limitations.
-   `README.md` with installation, configuration, and run instructions.
-   Demonstration-ready evaluation report.

### Acceptance checks

-   The complete workflow runs from input to report.
-   All six criteria appear consistently.
-   Evidence and timestamps are traceable to their source.
-   No API secrets are committed.
-   Known limitations are documented.

------------------------------------------------------------------------

## Proposed project folder structure

``` text
online-class-evaluator/
│
├── app.py
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── modules/
│   ├── __init__.py
│   ├── input_manager.py
│   ├── vtt_parser.py
│   ├── transcript_analyzer.py
│   ├── video_analyzer.py
│   ├── audio_analyzer.py
│   ├── scoring_engine.py
│   └── report_generator.py
│
├── services/
│   ├── __init__.py
│   ├── gemini_service.py
│   └── video_service.py
│
├── prompts/
│   ├── __init__.py
│   └── evaluation_prompt.py
│
├── models/
│   └── __init__.py
│
├── utils/
│   ├── __init__.py
│   └── helpers.py
│
├── uploads/
├── outputs/
├── tests/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Initial end-to-end scope

The first working demonstration should complete this flow:

``` text
Video upload or supported video link
                +
          VTT upload
                |
                v
       Input validation
                |
                v
          VTT parsing
                |
                v
       Gemini transcript analysis
                |
                v
       Six-criteria scoring
                |
                v
        Overall class rating
                |
                v
        Evaluation report
```

Video frame analysis and audio analysis are separate follow-on
milestones. The report must clearly identify which evidence sources have
actually been analysed.

## Scope boundaries for the initial prototype

**Included** - Streamlit single-page interface. - Video upload and
supported video links. - VTT transcript upload and timestamp parsing. -
Gemini-only transcript evaluation. - Six fixed evaluation criteria. -
Evidence-based scoring and report. - Modular video and audio analysis
components.

**Not included initially** - User accounts and authentication. -
Database and persistent evaluation history. - Microservices or
distributed processing. - Real-time class monitoring. - Complex
dashboards and analytics. - Automated deployment infrastructure.

## Definition of done

The prototype is ready for its initial demonstration when a user can
provide a supported class recording and its VTT transcript, run a
Gemini-based evaluation, and receive a report containing an overall
rating, six criterion results, positive observations, improvement areas,
timestamped transcript evidence, and practical recommendations. Any
visual or audio conclusions must wait until their corresponding analysis
components have actually processed that evidence.
