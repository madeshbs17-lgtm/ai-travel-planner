
from datetime import date, timedelta

from app.agents.budget_agent import budget_agent

start = date.today() + timedelta(days=1)
end = start + timedelta(days=3)

state = {
    "trip_request": {
        "start_date": start.isoformat(),
        "end_date": end.isoformat(),
        "travellers": [
            {"age": 22},
            {"age": 24}
        ],
        "accommodation": "budget",
        "food_preference": "vegetarian",
        "budget": 30000
    },
    "transport_data": {
        "total_cost": 9648.52
    }
}

result = budget_agent(state)

print("\n========== BUDGET TEST ==========\n")

for key, value in result.get(
    "budget_breakdown", {}
).items():

    print(f"{key}: {value}")

print("Errors:", result.get("errors", []))
