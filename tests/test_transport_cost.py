
from app.tools.transport_cost import TransportCostCalculator

calculator = TransportCostCalculator()

result = calculator.calculate_car_cost(
    distance_km=560,
    mileage=15,
    fuel_price=105,
    toll_rate=1.5,
    travellers=4,
    round_trip=True
)

print("\n========== TRANSPORT COST TEST ==========\n")

for key, value in result.items():
    print(f"{key}: {value}")

assert result["total_distance_km"] == 1120
assert result["fuel_cost"] == 7840
assert result["toll_cost"] == 1680
assert result["total_cost"] == 9520
assert result["cost_per_person"] == 2380

print("\nAll transport cost assertions passed!")
