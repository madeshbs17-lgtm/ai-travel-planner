
import json
from datetime import date, timedelta

from app.graph.workflow import travel_graph


trip_request = {
    "origin": "Chennai",
    "destination": "Ooty",

    "start_date": str(
        date.today() + timedelta(days=10)
    ),

    "end_date": str(
        date.today() + timedelta(days=13)
    ),

    "travellers": [
        {"age": 22},
        {"age": 23},
        {"age": 45},
        {"age": 10}
    ],

    "budget": 30000,
    "transport": "car",
    "accommodation": "budget",
    "food_preference": "vegetarian",
    "interests": ["nature", "sightseeing"],
    "travel_pace": "moderate"
}


initial_state = {
    "trip_request": trip_request,
    "errors": []
}


result = travel_graph.invoke(initial_state)

print("\n========== GRAPH OUTPUT ==========\n")

print(json.dumps(result, indent=4))



print(travel_graph.get_graph().draw_mermaid())