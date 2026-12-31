
from app.tools.maps import MapsTool


maps = MapsTool()

print("\n========== GEOCODING TEST ==========\n")

location = maps.geocode("Chennai, Tamil Nadu")

print(location)


print("\n========== ROUTING TEST ==========\n")

route = maps.get_route(
    "Chennai, Tamil Nadu",
    "Ooty, Tamil Nadu"
)

print("Origin:", route["origin"]["resolved_name"])

print("Destination:", route["destination"]["resolved_name"])

print("Distance:", route["distance_km"], "km")

print("Duration:", route["duration_hours"], "hours")

print(
    "Route coordinate count:",
    len(route["route_coordinates"])
)

print("Source:", route["source"])

print("\nAll maps tests completed!")
