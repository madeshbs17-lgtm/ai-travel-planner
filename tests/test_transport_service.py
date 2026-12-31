
from app.services.transport_service import TransportService

service = TransportService()

result = service.plan_car_trip(
    origin="Chennai, Tamil Nadu",
    destination="Ooty, Tamil Nadu",
    travellers=4,
    mileage=15,
    fuel_price=105,
    round_trip=True
)

print("\n========== TRANSPORT SERVICE TEST ==========\n")

print("Origin:", result["origin"]["resolved_name"])
print("Destination:", result["destination"]["resolved_name"])
print("One-way distance:", result["distance_km"], "km")
print("One-way duration:", result["duration_hours"], "hours")
print("Fuel cost:", result["fuel_cost"])
print("Estimated toll:", result["toll_cost"])
print("Total cost:", result["total_cost"])
print("Cost per person:", result["cost_per_person"])
print("Source:", result["source"])
print("Estimated:", result["is_estimated"])
