
from pydantic import BaseModel, Field
from typing import Literal, Optional


class EventInfo(BaseModel):

    name: str
    date: str
    location: str
    description: str

    ticket_price: Optional[float] = Field(
        default=None, ge=0
    )

    source_url: str


class SafetyInfo(BaseModel):

    title: str
    description: str

    severity: Literal[
        "low",
        "medium",
        "high"
    ]

    recommendation: str
    source_url: str


class TravelIntelligenceOutput(BaseModel):

    events: list[EventInfo] = Field(
        default_factory=list
    )

    safety_alerts: list[SafetyInfo] = Field(
        default_factory=list
    )
