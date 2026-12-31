
from uuid import uuid4

from pydantic import ValidationError

from app.models.request import TripRequest
from app.graph.state import TravelState


def validate_trip_node(state: TravelState) -> dict:

    print("Validating trip request...")

    try:
        trip = TripRequest.model_validate(
            state["trip_request"]
        )

        trip_info = {
            "origin": trip.origin,
            "destination": trip.destination,
            "total_travellers": trip.total_travellers,
            "total_days": trip.total_days,
            "total_nights": trip.total_nights,
            "budget": trip.budget,
            "transport": trip.transport
        }

        return {
            "trip_id": str(uuid4()),
            "trip_request": trip.model_dump(mode="json"),
            "trip_info": trip_info,
            "is_valid": True,
            "status": "validated",
            "replan_count": 0
        }

    except ValidationError as error:

        return {
            "is_valid": False,
            "status": "failed",
            "errors": [str(error)]
        }


def final_response_node(state: dict) -> dict:

    request = state.get("trip_request", {})

    errors = state.get("errors", [])

    transport = state.get("transport_data", {})
    budget = state.get("budget_breakdown", {})
    itinerary = state.get("itinerary", {})

    if not state.get("is_valid", False):

        status = "failed"

    elif not transport:

        status = "failed"

    elif errors or not budget or not itinerary:

        status = "partial"

    else:

        status = "completed"

    response = {
        "trip_id": state.get("trip_id"),
        "origin": request.get("origin"),
        "destination": request.get("destination"),
        "transport": transport,
        "weather": state.get("weather_data", []),
        "hotels": state.get("hotel_data", []),
        "restaurants": state.get("food_data", []),
        "attractions": state.get("attractions", []),
        "events": state.get("events", []),
        "safety_alerts": state.get(
            "safety_alerts", []
        ),
        "budget": budget,
        "itinerary": itinerary,
        "errors": errors,
        "status": status,
        "disclaimers": [
            "Travel expenses are estimates.",
            "Hotel and ticket availability are not verified.",
            "Weather forecasts may change.",
            "Absence of safety alerts does not guarantee safety."
        ]
    }

    return {
        "final_response": response,
        "status": status
    }
