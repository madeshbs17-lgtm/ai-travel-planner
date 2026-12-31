
from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


# 1. Transport Agent
class TransportOption(BaseModel):
    mode: Literal["car", "train", "flight", "bus"]
    distance_km: float | None = Field(default=None, ge=0)
    duration_hours: float = Field(ge=0)

    fuel_cost: float = Field(default=0, ge=0)
    toll_cost: float = Field(default=0, ge=0)
    ticket_cost: float = Field(default=0, ge=0)
    total_cost: float = Field(ge=0)

    suggested_stops: list[str] = Field(default_factory=list)
    source: str | None = None
    is_estimated: bool = True


# 2. Hotel Agent
class Hotel(BaseModel):
    name: str
    location: str
    accommodation_type: str

    rating: float | None = Field(default=None, ge=0, le=5)
    price_per_night: float = Field(ge=0)

    amenities: list[str] = Field(default_factory=list)
    booking_url: str | None = None
    is_estimated: bool = True


# 3. Food Agent
class Restaurant(BaseModel):
    name: str
    location: str
    cuisine: str

    average_cost_per_person: float = Field(ge=0)
    vegetarian_available: bool | None = None
    rating: float | None = Field(default=None, ge=0, le=5)
    opening_hours: str | None = None


# 4. Weather Agent
class Weather(BaseModel):
    date: date
    min_temperature: float
    max_temperature: float

    rain_probability: float | None = Field(
        default=None, ge=0, le=100
    )

    condition: str
    wind_speed: float = Field(ge=0)
    data_type: Literal["forecast", "seasonal_estimate"]


# 5. Attractions Agent
class Attraction(BaseModel):
    name: str
    location: str
    description: str
    category: str

    entry_fee: float | None = Field(default=None, ge=0)
    visit_duration_hours: float = Field(gt=0)

    opening_hours: str | None = None
    indoor: bool | None = None


# 6. Events Agent
class Event(BaseModel):
    name: str
    date: date
    location: str
    description: str

    ticket_price: float | None = Field(default=None, ge=0)
    source_url: str | None = None


# 7. Safety Agent
class SafetyAlert(BaseModel):
    title: str
    description: str

    severity: Literal["low", "medium", "high"]

    recommendation: str
    source_url: str | None = None


# 8. Budget Agent
class BudgetBreakdown(BaseModel):
    transport: float = Field(default=0, ge=0)
    accommodation: float = Field(default=0, ge=0)
    food: float = Field(default=0, ge=0)
    activities: float = Field(default=0, ge=0)
    miscellaneous: float = Field(default=0, ge=0)
    contingency: float = Field(default=0, ge=0)

    user_budget: float = Field(gt=0)

    @property
    def total_cost(self) -> float:
        return round(
            self.transport
            + self.accommodation
            + self.food
            + self.activities
            + self.miscellaneous
            + self.contingency,
            2
        )

    @property
    def remaining_budget(self) -> float:
        return round(self.user_budget - self.total_cost, 2)

    @property
    def within_budget(self) -> bool:
        return self.total_cost <= self.user_budget


# 9. Itinerary Agent
class Activity(BaseModel):
    time: str
    activity: str
    location: str

    estimated_cost: float = Field(default=0, ge=0)
    notes: str = ""


class DailyItinerary(BaseModel):
    day: int = Field(ge=1)
    date: date

    activities: list[Activity] = Field(default_factory=list)

    @property
    def estimated_daily_cost(self) -> float:
        return round(
            sum(a.estimated_cost for a in self.activities),
            2
        )


class Itinerary(BaseModel):
    destination: str
    summary: str

    days: list[DailyItinerary]


# 10. Final Trip Response
class TripResponse(BaseModel):
    trip_id: str
    origin: str
    destination: str

    transport: TransportOption | None = None

    hotels: list[Hotel] = Field(default_factory=list)
    restaurants: list[Restaurant] = Field(default_factory=list)
    weather: list[Weather] = Field(default_factory=list)
    attractions: list[Attraction] = Field(default_factory=list)
    events: list[Event] = Field(default_factory=list)
    safety_alerts: list[SafetyAlert] = Field(default_factory=list)

    budget: BudgetBreakdown | None = None
    itinerary: Itinerary | None = None

    errors: list[str] = Field(default_factory=list)

    status: Literal[
        "pending", "completed", "partial", "failed"
    ] = "pending"
