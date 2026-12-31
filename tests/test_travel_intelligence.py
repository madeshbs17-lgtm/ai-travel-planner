
from datetime import date, timedelta

from app.tools.travel_intelligence import (
    TravelIntelligenceTool
)

tool = TravelIntelligenceTool()

start = date.today() + timedelta(days=1)
end = start + timedelta(days=5)

result = tool.get_travel_intelligence(
    destination="Ooty, Tamil Nadu",
    start_date=start.isoformat(),
    end_date=end.isoformat()
)

print("\n========== TRAVEL INTELLIGENCE ==========\n")

print("Destination:", result["destination"])
print("Status:", result["status"])
print("Source:", result["source"])

print("\n========== EVENTS SEARCH ==========\n")

for event in result["events"]:

    print("Title:", event["title"])
    print("URL:", event["url"])
    print("Content:", event["content"])
    print("-" * 50)

print("\n========== SAFETY SEARCH ==========\n")

for alert in result["safety_alerts"]:

    print("Title:", alert["title"])
    print("URL:", alert["url"])
    print("Content:", alert["content"])
    print("-" * 50)

if result["errors"]:
    print("\nErrors:", result["errors"])
