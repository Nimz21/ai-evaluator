
from google.genai import types

from config.settings import GEMINI_MODEL
from models.evaluation_models import TranscriptEvaluation
from prompts.evaluation_prompt import EVALUATION_SYSTEM_PROMPT
from services.gemini_service import get_gemini_client


def analyze_transcript(transcript_text, parsed_transcript=None):
    """
    Evaluate a timestamped transcript using Google Gemini.

    Returns a validated TranscriptEvaluation object.
    """

    if not transcript_text or not transcript_text.strip():
        raise ValueError("Transcript is empty.")

    client = get_gemini_client()

    prompt = f"""
Evaluate the following online class transcript.

Use the evaluation instructions provided in the system
instructions.

TRANSCRIPT:

{transcript_text}
"""

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=EVALUATION_SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_json_schema=TranscriptEvaluation.model_json_schema(),
            temperature=0.2,
            max_output_tokens=8000
        )
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty evaluation.")

    try:
        evaluation = TranscriptEvaluation.model_validate_json(
            response.text
        )
    except Exception as error:
        raise RuntimeError(
            f"Gemini returned an invalid evaluation response: {error}"
        )

    return evaluation
