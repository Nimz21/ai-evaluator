
# from config.settings import EVALUATION_CRITERIA


# MINIMUM_ASSESSABLE_CRITERIA = 2


# def get_score_label(score):
#     """Return a descriptive label for an individual score."""

#     if score <= 2:
#         return "Very Weak"

#     if score <= 4:
#         return "Below Expectations"

#     if score <= 6:
#         return "Average"

#     if score <= 8:
#         return "Good"

#     return "Excellent"


# def get_overall_rating(score):
#     """Convert the average score into an overall rating."""

#     if score < 4:
#         return "Poor"

#     if score < 6:
#         return "Average"

#     if score < 8:
#         return "Good"

#     return "Excellent"


# def calculate_overall_score(evaluation):
#     """
#     Calculate a provisional overall score from assessable criteria.

#     Only criteria with status='assessable' and a valid score
#     between 1 and 10 are included.
#     """

#     criteria = evaluation.get("criteria", [])

#     assessed_criteria = []
#     excluded_criteria = []

#     seen_criteria = set()

#     for criterion in criteria:

#         name = criterion.get("criterion", "Unknown")
#         score = criterion.get("score")
#         status = criterion.get("status")

#         # Avoid counting duplicate criteria.
#         if name in seen_criteria:
#             excluded_criteria.append({
#                 "criterion": name,
#                 "reason": "Duplicate criterion returned."
#             })
#             continue

#         seen_criteria.add(name)

#         # Exclude unknown criteria.
#         if name not in EVALUATION_CRITERIA:
#             excluded_criteria.append({
#                 "criterion": name,
#                 "reason": "Unknown evaluation criterion."
#             })
#             continue

#         # Include only explicitly assessable criteria.
#         if status != "assessable":
#             excluded_criteria.append({
#                 "criterion": name,
#                 "reason": status or "Not assessable."
#             })
#             continue

#         # Check that the score is valid.
#         if (
#             not isinstance(score, (int, float))
#             or isinstance(score, bool)
#             or not 1 <= score <= 10
#         ):
#             excluded_criteria.append({
#                 "criterion": name,
#                 "reason": "Missing or invalid score."
#             })
#             continue

#         assessed_criteria.append({
#             "criterion": name,
#             "score": float(score),
#             "label": get_score_label(score)
#         })

#     # Identify any missing criteria.
#     for name in EVALUATION_CRITERIA:

#         if name not in seen_criteria:
#             excluded_criteria.append({
#                 "criterion": name,
#                 "reason": "Criterion missing from evaluation."
#             })

#     assessed_count = len(assessed_criteria)

#     if assessed_count < MINIMUM_ASSESSABLE_CRITERIA:

#         return {
#             "overall_score": None,
#             "overall_rating": None,
#             "assessed_count": assessed_count,
#             "total_criteria": len(EVALUATION_CRITERIA),
#             "assessed_criteria": assessed_criteria,
#             "excluded_criteria": excluded_criteria,
#             "rating_available": False,
#             "rating_scope": "Transcript-only provisional evaluation"
#         }

#     total_score = sum(
#         item["score"]
#         for item in assessed_criteria
#     )

#     average_score = round(
#         total_score / assessed_count,
#         2
#     )

#     return {
#         "overall_score": average_score,
#         "overall_rating": get_overall_rating(average_score),
#         "assessed_count": assessed_count,
#         "total_criteria": len(EVALUATION_CRITERIA),
#         "assessed_criteria": assessed_criteria,
#         "excluded_criteria": excluded_criteria,
#         "rating_available": True,
#         "rating_scope": "Transcript-only provisional evaluation"
#     }


from config.settings import EVALUATION_CRITERIA


MINIMUM_ASSESSABLE_CRITERIA = 3

VALID_ASSESSMENT_STATUSES = {
    "met",
    "partially_met",
    "not_met"
}


def get_score_label(score):
    """Return a descriptive label for an individual score."""

    if score <= 2:
        return "Very Weak"

    if score <= 4:
        return "Below Expectations"

    if score <= 6:
        return "Average"

    if score <= 8:
        return "Good"

    return "Excellent"


def get_overall_rating(score):
    """Convert the average score into an overall rating."""

    if score < 4:
        return "Poor"

    if score < 6:
        return "Average"

    if score < 8:
        return "Good"

    return "Excellent"


def calculate_overall_score(evaluation):
    """
    Calculate a provisional transcript-based overall score.

    A criterion is included only when:
    - Its name matches a configured evaluation criterion.
    - Its status is met, partially_met or not_met.
    - Its score is a valid number between 1 and 10.
    """

    criteria = evaluation.get("criteria", [])

    assessed_criteria = []
    excluded_criteria = []

    seen_criteria = set()

    for criterion in criteria:

        name = criterion.get("criterion", "Unknown")
        score = criterion.get("score")
        status = criterion.get("status")

        # Avoid duplicate criteria.
        if name in seen_criteria:

            excluded_criteria.append({
                "criterion": name,
                "reason": "Duplicate criterion returned."
            })

            continue

        seen_criteria.add(name)

        # Check whether the criterion is configured.
        if name not in EVALUATION_CRITERIA:

            excluded_criteria.append({
                "criterion": name,
                "reason": "Unknown evaluation criterion."
            })

            continue

        # Check assessment status.
        if status not in VALID_ASSESSMENT_STATUSES:

            excluded_criteria.append({
                "criterion": name,
                "reason": f"Not assessable. Status: {status}"
            })

            continue

        # Check score validity.
        if (
            not isinstance(score, (int, float))
            or isinstance(score, bool)
            or not 1 <= score <= 10
        ):

            excluded_criteria.append({
                "criterion": name,
                "reason": "Missing or invalid score."
            })

            continue

        assessed_criteria.append({
            "criterion": name,
            "score": float(score),
            "status": status,
            "label": get_score_label(score),
            "evidence_count": len(
                criterion.get("evidence", [])
            )
        })

    # Identify missing criteria.
    for name in EVALUATION_CRITERIA:

        if name not in seen_criteria:

            excluded_criteria.append({
                "criterion": name,
                "reason": "Criterion missing from evaluation."
            })

    assessed_count = len(assessed_criteria)

    # Require a minimum number of assessed criteria.
    if assessed_count < MINIMUM_ASSESSABLE_CRITERIA:

        return {
            "overall_score": None,
            "overall_rating": None,
            "assessed_count": assessed_count,
            "minimum_required": MINIMUM_ASSESSABLE_CRITERIA,
            "total_criteria": len(EVALUATION_CRITERIA),
            "assessed_criteria": assessed_criteria,
            "excluded_criteria": excluded_criteria,
            "rating_available": False,
            "rating_scope": "Transcript-only provisional evaluation"
        }

    # Calculate average.
    total_score = sum(
        item["score"]
        for item in assessed_criteria
    )

    average_score = round(
        total_score / assessed_count,
        2
    )

    return {
        "overall_score": average_score,
        "overall_rating": get_overall_rating(average_score),
        "assessed_count": assessed_count,
        "minimum_required": MINIMUM_ASSESSABLE_CRITERIA,
        "total_criteria": len(EVALUATION_CRITERIA),
        "assessed_criteria": assessed_criteria,
        "excluded_criteria": excluded_criteria,
        "rating_available": True,
        "rating_scope": "Transcript-only provisional evaluation"
    }

