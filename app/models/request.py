
from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, model_validator


class Traveller(BaseModel):
    age: int = Field(ge=0, le=120)


class TripRequest(BaseModel):
    origin: str = Field(min_length=2)
    destination: str = Field(min_length=2)

    start_date: date
    end_date: date

    travellers: list[Traveller] = Field(min_length=1)
    budget: float = Field(gt=0)

    transport: Literal[
        "car", "train", "flight", "bus"
    ]

    accommodation: Literal[
        "budget", "standard", "luxury", "hostel"
    ] = "budget"

    food_preference: Literal[
        "vegetarian", "non_vegetarian", "vegan", "any"
    ] = "any"

    interests: list[str] = Field(default_factory=list)

    travel_pace: Literal[
        "relaxed", "moderate", "fast"
    ] = "moderate"

    @model_validator(mode="after")
    def validate_trip(self):

        if self.end_date < self.start_date:
            raise ValueError(
                "End date cannot be before start date"
            )

        if self.start_date < date.today():
            raise ValueError(
                "Start date cannot be in the past"
            )

        if (
            self.origin.strip().casefold()
            == self.destination.strip().casefold()
        ):
            raise ValueError(
                "Origin and destination must be different"
            )

        return self

    @property
    def total_travellers(self) -> int:
        return len(self.travellers)

    @property
    def total_days(self) -> int:
        return (self.end_date - self.start_date).days + 1

    @property
    def total_nights(self) -> int:
        return (self.end_date - self.start_date).days
