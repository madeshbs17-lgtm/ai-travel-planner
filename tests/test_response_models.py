
from app.models.response import (
    TransportOption,
    Hotel,
    BudgetBreakdown,
    TripResponse
)


transport = TransportOption(
    mode="car",
    distance_km=550,
    duration_hours=10,
    fuel_cost=3500,
    toll_cost=1000,
    total_cost=4500
)

hotel = Hotel(
    name="Sample Budget Hotel",
    location="Ooty",
    accommodation_type="budget",
    rating=4.2,
    price_per_night=2000
)

budget = BudgetBreakdown(
    transport=4500,
    accommodation=6000,
    food=5000,
    activities=3000,
    miscellaneous=1000,
    contingency=1500,
    user_budget=30000
)

trip = TripResponse(
    trip_id="TRIP001",
    origin="Chennai",
    destination="Ooty",
    transport=transport,
    hotels=[hotel],
    budget=budget,
    status="partial"
)

print("Response models validated successfully!")

print(trip.model_dump_json(indent=4))

print("Total cost:", budget.total_cost)
print("Remaining budget:", budget.remaining_budget)
print("Within budget:", budget.within_budget)
    