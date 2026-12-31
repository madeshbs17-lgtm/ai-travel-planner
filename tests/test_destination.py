
from app.tools.destination import DestinationTool

tool = DestinationTool()

result = tool.get_destination_info(
    destination="Ooty, Tamil Nadu",
    radius=10000,
    limit=5
)

print("\n========== DESTINATION TEST ==========\n")

print("Destination:", result["destination"])
print("Status:", result["status"])
print("Source:", result["source"])

categories = [
    "hotels",
    "hostels",
    "restaurants",
    "attractions",
    "museums",
    "parks"
]

for category in categories:

    print(f"\n========== {category.upper()} ==========\n")

    places = result[category]

    if not places:
        print("No places found")
        continue

    for i, place in enumerate(places, start=1):

        print(f"{i}. {place['name']}")
        print("Address:", place["address"])
        print("Distance:", place["distance_m"], "metres")
        print("-" * 40)

if result["errors"]:

    print("\n========== ERRORS ==========\n")

    for error in result["errors"]:
        print(error)
