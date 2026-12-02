
from typing import Literal, Optional

from pydantic import BaseModel, Field


class EvidenceItem(BaseModel):
    start_time: str = Field(
        description="Start timestamp copied from the VTT caption."
    )
    end_time: str = Field(
        description="End timestamp copied from the VTT caption."
    )
    quote: str = Field(
        description="Exact words from the transcript."
    )
    observation: str = Field(
        description="What this evidence demonstrates."
    )


class CriterionEvaluation(BaseModel):
    criterion: str

    score: Optional[int] = Field(
        default=None,
        ge=1,
        le=10,
        description="Score from 1 to 10. Null when evidence is insufficient."
    )

    status: Literal[
        "met",
        "partially_met",
        "not_met",
        "insufficient_evidence"
    ]

    explanation: str

    evidence: list[EvidenceItem] = Field(
        default_factory=list
    )


class TranscriptEvaluation(BaseModel):
    overall_summary: str

    strengths: list[str] = Field(
        default_factory=list
    )

    improvements: list[str] = Field(
        default_factory=list
    )

    criteria: list[CriterionEvaluation]

    transcript_limitations: list[str] = Field(
        default_factory=list,
        description=(
            "Important things that cannot be verified from the transcript."
        )
    )
