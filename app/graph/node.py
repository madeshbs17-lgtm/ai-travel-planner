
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
