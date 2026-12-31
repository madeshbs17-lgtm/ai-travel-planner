
from datetime import date, timedelta

from app.graph.workflow import travel_graph
from app.graph.node import final_response_node
from app.graph.routing import route_after_budget


start = date.today() + timedelta(days=1)
end = start + timedelta(days=3)


valid_request = {
    "origin": "Chennai",
    "destination": "Ooty",
    "start_date": start.isoformat(),
    "end_date": end.isoformat(),
    "transport": "car",
    "travellers": [{"age": 22}],
    "budget": 30000,
    "accommodation": "budget",
    "food_preference": "vegetarian"
}


# Test 1: Invalid budget

result = travel_graph.invoke({
    "trip_request": {
        **valid_request,
        "budget": -5000
    },
    "errors": []
})

assert result["final_response"]["status"] == "failed"

print("Test 1 passed: Invalid budget")


# Test 2: Invalid travel dates

result = travel_graph.invoke({
    "trip_request": {
        **valid_request,
        "end_date": date.today().isoformat()
    },
    "errors": []
})

assert result["final_response"]["status"] == "failed"

print("Test 2 passed: Invalid dates")


# Test 3: Same origin and destination

result = travel_graph.invoke({
    "trip_request": {
        **valid_request,
        "destination": "Chennai"
    },
    "errors": []
})

assert result["final_response"]["status"] == "failed"

print("Test 3 passed: Same origin and destination")


# Test 4: Simulated transport failure

result = final_response_node({
    "is_valid": True,
    "trip_request": valid_request,
    "transport_data": {},
    "errors": ["Transport API unavailable"]
})

assert result["status"] == "failed"

print("Test 4 passed: Transport failure")


# Test 5: Simulated weather failure

result = final_response_node({
    "is_valid": True,
    "trip_request": valid_request,
    "transport_data": {"total_cost": 9000},
    "budget_breakdown": {"total_cost": 20000},
    "itinerary": {"days": []},
    "errors": ["Weather API unavailable"]
})

assert result["status"] == "partial"

print("Test 5 passed: Partial failure")


# Test 6: Missing budget

assert route_after_budget({
    "budget_breakdown": {}
}) == "final_response"

print("Test 6 passed: Missing budget")


print("\nAll 6 error handling tests passed!")
