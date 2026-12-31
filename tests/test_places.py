
from app.tools.places import PlacesTool

places = PlacesTool()

location = places.geocode(
    "Salem, Tamil Nadu"
)

results = places.search_nearby(
    latitude=location["latitude"],
    longitude=location["longitude"],
    category="catering.restaurant",
    radius=5000,
    limit=3
)

print("\n========== PLACES TEST ==========\n")

for place in results:
    print("Name:", place["name"])
    print("Address:", place["address"])
    print("Distance:", place["distance_m"], "metres")
    print("-" * 40)

print("Total places found:", len(results))
