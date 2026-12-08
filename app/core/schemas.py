from typing import Any
from pydantic import BaseModel, Field


class IntentRequest(BaseModel):
    """Incoming natural language command from the frontend."""

    text: str = Field(
        ...,
        min_length=3,
        description="The user's natural language command",
        examples=["Compare three laptops based on price and performance"],
    )


class IntentAnalysis(BaseModel):
    """Structured breakdown of a user's intent."""

    intent_type: str
    entities: dict[str, Any] = Field(default_factory=dict)
    required_actions: list[str] = Field(default_factory=list)
    constraints: list[str] = Field(default_factory=list)
    needs_clarification: bool = False
    clarification_question: str | None = None
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)