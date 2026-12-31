
from math import radians, sin, cos, asin, sqrt

from app.tools.maps import MapsTool


class TransportEstimator:

    def __init__(self):
        self.maps = MapsTool()

    FARE_RATES = {
        "train": {
            "budget": 0.6,
            "standard": 1.5,
            "premium": 2.5
        },
        "bus": {
            "budget": 1.2,
            "standard": 2.0,
            "premium": 3.0
        },
        "flight": {
            "budget": 4.0,
            "standard": 6.0,
            "premium": 10.0
        }
    }

    AVERAGE_SPEED = {
        "train": 65,
        "bus": 50,
        "flight": 750
    }

    MINIMUM_FARE = {
        "train": 100,
        "bus": 200,
        "flight": 2500
    }

    def _air_distance(self, origin, destination):

        lat1 = radians(origin["latitude"])
        lon1 = radians(origin["longitude"])

        lat2 = radians(destination["latitude"])
        lon2 = radians(destination["longitude"])

        dlat = lat2 - lat1
        dlon = lon2 - lon1

        a = (
            sin(dlat / 2) ** 2
            + cos(lat1) * cos(lat2)
            * sin(dlon / 2) ** 2
        )

        return 6371 * 2 * asin(sqrt(min(1, a)))

    def estimate(
        self,
        origin: str,
        destination: str,
        mode: str,
        travellers: int,
        travel_class: str = "standard",
        round_trip: bool = True
    ) -> dict:

        if mode not in self.FARE_RATES:
            raise ValueError("Unsupported transport mode")

        if travel_class not in self.FARE_RATES[mode]:
            raise ValueError("Invalid travel class")

        if travellers <= 0:
            raise ValueError("Invalid traveller count")

        if mode == "flight":

            origin_data = self.maps.geocode(origin)

            destination_data = self.maps.geocode(
                destination
            )

            distance = self._air_distance(
                origin_data,
                destination_data
            )

            distance_type = "straight_line"

        else:

            route = self.maps.get_route(
                origin,
                destination
            )

            distance = route["distance_km"]
            distance_type = "road_distance"

        rate = self.FARE_RATES[mode][travel_class]

        ticket_cost = max(
            distance * rate,
            self.MINIMUM_FARE[mode]
        )

        duration = distance / self.AVERAGE_SPEED[mode]

        if mode == "flight":
            duration += 2.5

        journeys = 2 if round_trip else 1

        total_cost = (
            ticket_cost * travellers * journeys
        )

        return {
            "mode": mode,
            "origin": origin,
            "destination": destination,
            "travel_class": travel_class,
            "distance_km": round(distance, 2),
            "distance_type": distance_type,
            "duration_hours": round(duration, 2),
            "travellers": travellers,
            "ticket_cost": round(ticket_cost, 2),
            "round_trip": round_trip,
            "total_cost": round(total_cost, 2),
            "cost_per_person": round(
                total_cost / travellers, 2
            ),
            "currency": "INR",
            "source": "Geoapify and Python estimation",
            "is_estimated": True,
            "availability_verified": False
        }
