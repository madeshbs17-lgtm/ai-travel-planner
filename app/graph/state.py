
import operator
from typing import TypedDict, Annotated, NotRequired


class TravelState(TypedDict):

    # Trip information
    trip_id: NotRequired[str]
    trip_request: dict
    trip_info: NotRequired[dict]

    # Specialized agent outputs
    transport_data: NotRequired[dict]
    weather_data: NotRequired[list[dict]]
    hotel_data: NotRequired[list[dict]]
    food_data: NotRequired[list[dict]]
    attractions: NotRequired[list[dict]]
    events: NotRequired[list[dict]]
    safety_alerts: NotRequired[list[dict]]

    # Final planning outputs
    budget_breakdown: NotRequired[dict]
    itinerary: NotRequired[dict]
    final_response: NotRequired[dict]

    # Workflow control
    status: NotRequired[str]
    is_valid: NotRequired[bool]
    replan_count: NotRequired[int]

    # Shared error tracking
    errors: Annotated[list[str], operator.add]
