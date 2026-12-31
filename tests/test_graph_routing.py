
from app.graph.routing import (
    route_after_validation,
    route_after_budget
)


assert route_after_validation({
    "is_valid": False
}) == "final_response"


assert route_after_validation({
    "is_valid": True
}) == [
    "transport",
    "weather",
    "destination",
    "intelligence"
]


assert route_after_budget({
    "budget_breakdown": {}
}) == "final_response"


assert route_after_budget({
    "budget_breakdown": {
        "total_cost": 23923.37,
        "within_budget": True
    }
}) == "itinerary"


assert route_after_budget({
    "budget_breakdown": {
        "total_cost": 35000,
        "within_budget": False
    }
}) == "itinerary"


print("All 5 routing tests passed!")
