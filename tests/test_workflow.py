
import json
import time

from datetime import date, timedelta
from pathlib import Path

from app.graph.workflow import travel_graph


start = date.today() + timedelta(days=1)
end = start + timedelta(days=3)

trip_request = {
    "origin": "Chennai, Tamil Nadu",
    "destination": "Ooty, Tamil Nadu",
    "start_date": start.isoformat(),
    "end_date": end.isoformat(),
    "transport": "car",
    "travellers": [
        {"age": 22},
        {"age": 24}
    ],
    "budget": 30000,
    "accommodation": "budget",
    "food_preference": "vegetarian",
    "interests": [
        "nature",
        "adventure"
    ],
    "travel_pace": "moderate"
}


initial_state = {
    "trip_request": trip_request,
    "errors": []
}


print("\n========== STARTING WORKFLOW ==========\n")

start_time = time.perf_counter()

result = travel_graph.invoke(initial_state)

execution_time = time.perf_counter() - start_time

response = result["final_response"]


print("\n========== TRIP SUMMARY ==========\n")

print("Trip ID:", response["trip_id"])
print("Origin:", response["origin"])
print("Destination:", response["destination"])
print("Status:", response["status"])

print(
    "Transport cost:",
    response["transport"].get("total_cost")
)

print(
    "Total estimated cost:",
    response["budget"].get("total_cost")
)

print(
    "Remaining budget:",
    response["budget"].get("remaining_budget")
)

print("Weather days:", len(response["weather"]))
print("Hotels:", len(response["hotels"]))
print("Restaurants:", len(response["restaurants"]))
print("Attractions:", len(response["attractions"]))
print("Events:", len(response["events"]))
print("Safety alerts:", len(response["safety_alerts"]))

print(
    "Itinerary days:",
    len(response["itinerary"].get("days", []))
)

print("Errors:", response["errors"])

print(
    f"Execution time: {execution_time:.2f} seconds"
)


# Save the complete travel plan

Path("data").mkdir(exist_ok=True)

with open(
    "data/travel_plan.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        response,
        file,
        indent=4,
        ensure_ascii=False,
        default=str
    )

print("\nTravel plan saved successfully!")
