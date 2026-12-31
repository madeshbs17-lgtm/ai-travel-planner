
from app.tools.maps import MapsTool
from app.tools.road_trip import RoadTripPlanner
from app.tools.transport_cost import TransportCostCalculator
from app.tools.transport_estimator import TransportEstimator


class TransportService:

    def __init__(self):

        self.maps = MapsTool()
        self.calculator = TransportCostCalculator()
        self.road_trip = RoadTripPlanner()
        self.estimator = TransportEstimator()

    
    def plan_transport(
        self,
        origin: str,
        destination: str,
        mode: str,
        travellers: int,
        round_trip: bool = True
    ) -> dict:

        if mode == "car":

            return self.plan_car_trip(
                origin=origin,
                destination=destination,
                travellers=travellers,
                round_trip=round_trip
            )

        return self.estimator.estimate(
            origin=origin,
            destination=destination,
            mode=mode,
            travellers=travellers,
            round_trip=round_trip
        )


    def plan_car_trip(
        self,
        origin: str,
        destination: str,
        travellers: int,
        mileage: float = 15.0,
        fuel_price: float = 105.0,
        toll_rate: float = 1.5,
        round_trip: bool = True
    ) -> dict:

        route = self.maps.get_route(
            origin,
            destination
        )

        costs = self.calculator.calculate_car_cost(
            distance_km=route["distance_km"],
            mileage=mileage,
            fuel_price=fuel_price,
            toll_rate=toll_rate,
            travellers=travellers,
            round_trip=round_trip
        )

        rest_stops = self.road_trip.plan_stops(route)

        overnight_stays = (
            self.road_trip.plan_overnight_stays(route)
        )

        return {
            "mode": "car",
            "origin": route["origin"],
            "destination": route["destination"],
            "distance_km": route["distance_km"],
            "duration_hours": route["duration_hours"],
            "route_coordinates": route["route_coordinates"],
            "fuel_cost": costs["fuel_cost"],
            "toll_cost": costs["toll_cost"],
            "total_cost": costs["total_cost"],
            "cost_per_person": costs["cost_per_person"],
            "cost_breakdown": costs,
            "suggested_stops": [
                f"{stop['type']} after approximately "
                f"{stop['after_hours']} driving hours"
                for stop in rest_stops + overnight_stays
            ],
            "rest_stops": rest_stops,
            "overnight_stays": overnight_stays,
            "source": route["source"],
            "is_estimated": True
        }
