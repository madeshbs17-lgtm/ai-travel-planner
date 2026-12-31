
import operator

from typing import TypedDict, Annotated


class TravelState(TypedDict, total=False):

    trip_id: str
    trip_request: dict
    trip_info: dict

    transport_data: dict
    weather_data: list[dict]

    hotel_data: list[dict]
    food_data: list[dict]
    attractions: list[dict]

    events: list[dict]
    safety_alerts: list[dict]

    budget_breakdown: dict
    itinerary: dict
    final_response: dict

    status: str
    is_valid: bool
    replan_count: int

    errors: Annotated[list[str], operator.add]
