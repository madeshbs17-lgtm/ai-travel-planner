
from app.graph.state import TravelState


def route_after_validation(state: TravelState):

    if not state.get("is_valid", False):

        return "final_response"

    return [
        "transport",
        "weather",
        "destination",
        "intelligence"
    ]


def route_after_budget(state: TravelState):

    budget = state.get("budget_breakdown", {})

    if not budget:

        return "final_response"

    return "itinerary"
