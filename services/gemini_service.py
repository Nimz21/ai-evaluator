from google import genai
from google.genai import types

from config.settings import GEMINI_API_KEY, GEMINI_MODEL
from models.evaluation_models import TranscriptEvaluation


def get_gemini_client():

    if not GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing. "
            "Please configure your .env file."
        )

    return genai.Client(api_key=GEMINI_API_KEY)


def test_gemini_connection():

    try:

        client = get_gemini_client()

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents="Reply with exactly: Gemini connection successful."
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return {
            "success": True,
            "message": response.text.strip()
        }

    except Exception as error:

        return {
            "success": False,
            "message": str(error)
        }


def generate_transcript_evaluation(prompt):

    client = get_gemini_client()

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_json_schema=TranscriptEvaluation.model_json_schema(),
            temperature=0.2
        )
    )

    if not response.text:
        raise RuntimeError(
            "Gemini returned an empty evaluation response."
        )

    try:

        evaluation = TranscriptEvaluation.model_validate_json(
            response.text
        )

        return evaluation

    except Exception as error:

        raise ValueError(
            f"Gemini returned an invalid evaluation response: {error}"
        )