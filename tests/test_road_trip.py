
from app.tools.maps import MapsTool
from app.tools.road_trip import RoadTripPlanner

maps = MapsTool()
planner = RoadTripPlanner()

route = maps.get_route(
    "Chennai, Tamil Nadu",
    "Ooty, Tamil Nadu"
)

print("Distance:", route["distance_km"], "km")
print("Duration:", route["duration_hours"], "hours")

stops = planner.plan_stops(route)

print("\n========== REST STOPS ==========\n")

for stop in stops:

    print("After:", stop["after_hours"], "hours")

    print("\nRestaurants:")

    for restaurant in stop["restaurants"]:
        print("-", restaurant["name"])

    print("\nFuel stations:")

    for station in stop["fuel_stations"]:
        print("-", station["name"])

    print("-" * 40)


overnight_stops = planner.plan_overnight_stays(route)

print("\n========== OVERNIGHT STAYS ==========\n")

if not overnight_stops:
    print("No overnight stay triggered by current rule")

for stop in overnight_stops:

    print("After:", stop["after_hours"], "hours")

    for hotel in stop["hotels"]:
        print("-", hotel["name"])
