
from datetime import date, timedelta

from app.models.request import TripRequest, Traveller


trip = TripRequest(
    origin="Chennai",
    destination="Ooty",
    start_date=date.today() + timedelta(days=10),
    end_date=date.today() + timedelta(days=13),

    travellers=[
        Traveller(age=22),
        Traveller(age=23),
        Traveller(age=45),
        Traveller(age=10)
    ],

    budget=30000,
    transport="car",
    accommodation="budget",
    food_preference="vegetarian",
    interests=["nature", "sightseeing"],
    travel_pace="moderate"
)

print("Trip request validated successfully!")

print(trip.model_dump_json(indent=4))

print("Total travellers:", trip.total_travellers)
print("Total days:", trip.total_days)
print("Total nights:", trip.total_nights)
