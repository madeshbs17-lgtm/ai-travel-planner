
from datetime import date, timedelta

from app.agents.transport_agent import transport_agent
from app.agents.weather_agent import weather_agent
from app.agents.destination_agent import destination_agent
from app.agents.intelligence_agent import intelligence_agent

from app.agents.budget_agent import budget_agent
from app.agents.itinerary_agent import itinerary_agent


start = date.today() + timedelta(days=1)
end = start + timedelta(days=3)

state = {
    "trip_request": {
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
    },
    "errors": []
}


agents = {
    "Transport Agent": transport_agent,
    "Weather Agent": weather_agent,
    "Destination Agent": destination_agent,
    "Intelligence Agent": intelligence_agent,
    "Budget Agent": budget_agent,
    "Itinerary Agent": itinerary_agent
}


for name, agent in agents.items():

    print(f"\n========== {name.upper()} ==========\n")

    result = agent(state)

    for key, value in result.items():

        if key == "errors":

            state["errors"].extend(value)

        else:

            state[key] = value

        if isinstance(value, list):

            print(f"{key}: {len(value)} items")

        elif isinstance(value, dict):
            print(f"{key}: {len(value)} fields")

        else:
            print(f"{key}: {value}")


print("\n========== FINAL SUMMARY ==========\n")

print(
    "Transport:",
    state.get("transport_data", {}).get("mode")
)

print(
    "Transport cost:",
    state.get("transport_data", {}).get("total_cost")
)

print("Weather days:", len(state.get("weather_data", [])))
print("Hotels:", len(state.get("hotel_data", [])))
print("Restaurants:", len(state.get("food_data", [])))
print("Attractions:", len(state.get("attractions", [])))
print("Events:", len(state.get("events", [])))
print("Safety alerts:", len(state.get("safety_alerts", [])))
print("Errors:", state["errors"])


print("\n========== BUDGET BREAKDOWN ==========\n")

for key, value in state.get(
    "budget_breakdown", {}
).items():

    print(f"{key}: {value}")


print("\n========== GENERATED ITINERARY ==========\n")

itinerary = state.get("itinerary", {})

print("Destination:", itinerary.get("destination"))
print("Summary:", itinerary.get("summary"))

for day in itinerary.get("days", []):

    print(f"\nDay {day['day']} - {day['date']}")

    for activity in day["activities"]:

        print(
            f"{activity['time']} | "
            f"{activity['activity']} | "
            f"{activity['location']} | "
            f"Rs. {activity['estimated_cost']}"
        )

        print("Notes:", activity.get("notes", ""))

    print(
        "Daily cost:",
        day.get("estimated_daily_cost")
    )

print("\nErrors:", state["errors"])

