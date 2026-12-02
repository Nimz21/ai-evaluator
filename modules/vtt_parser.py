
import re
import webvtt


def timestamp_to_seconds(timestamp):
    """
    Convert a WebVTT timestamp into seconds.

    Example:
    00:01:25.500 -> 85.5
    """

    timestamp = timestamp.strip()

    parts = timestamp.split(":")

    if len(parts) != 3:
        raise ValueError(f"Invalid timestamp: {timestamp}")

    hours = int(parts[0])
    minutes = int(parts[1])
    seconds = float(parts[2])

    return hours * 3600 + minutes * 60 + seconds


def parse_vtt(file_path):
    """
    Parse a VTT file into structured transcript captions.
    """

    try:
        captions = webvtt.read(str(file_path))

        transcript = []

        for index, caption in enumerate(captions, start=1):
            text = caption.text.strip()

            # Remove HTML tags, if present.
            text = re.sub(r"<[^>]+>", "", text)

            # Normalize whitespace.
            text = re.sub(r"\s+", " ", text).strip()

            # Skip empty captions.
            if not text:
                continue

            start_seconds = timestamp_to_seconds(caption.start)
            end_seconds = timestamp_to_seconds(caption.end)

            transcript.append({
                "id": index,
                "start": caption.start,
                "end": caption.end,
                "start_seconds": start_seconds,
                "end_seconds": end_seconds,
                "text": text
            })

        if not transcript:
            raise ValueError(
                "The VTT file does not contain any readable captions."
            )

        return transcript

    except Exception as error:
        raise ValueError(f"Unable to parse VTT transcript: {error}")


def get_transcript_statistics(transcript):
    """
    Calculate basic statistics from parsed captions.
    """

    if not transcript:
        return {
            "total_captions": 0,
            "total_words": 0,
            "duration_seconds": 0,
            "duration_minutes": 0
        }

    total_words = sum(
        len(caption["text"].split())
        for caption in transcript
    )

    first_start = min(
        caption["start_seconds"]
        for caption in transcript
    )

    last_end = max(
        caption["end_seconds"]
        for caption in transcript
    )

    duration = max(0, last_end - first_start)

    return {
        "total_captions": len(transcript),
        "total_words": total_words,
        "duration_seconds": round(duration, 2),
        "duration_minutes": round(duration / 60, 2)
    }


def build_transcript_text(transcript):
    """
    Convert structured captions into a readable transcript.
    Preserve timestamps for evidence-based evaluation.
    """

    lines = []

    for caption in transcript:
        lines.append(
            f"[{caption['start']} - {caption['end']}] "
            f"{caption['text']}"
        )

    return "\n".join(lines)
