
from math import radians, sin, cos, asin, sqrt

from app.tools.places import PlacesTool


class RoadTripPlanner:

    def __init__(self):
        self.places = PlacesTool()

    def _distance(self, point1, point2):

        lon1, lat1 = map(radians, point1)
        lon2, lat2 = map(radians, point2)

        dlon = lon2 - lon1
        dlat = lat2 - lat1

        a = (
            sin(dlat / 2) ** 2
            + cos(lat1) * cos(lat2)
            * sin(dlon / 2) ** 2
        )

        return 6371 * 2 * asin(sqrt(min(1, a)))

    def _get_route_point(
        self,
        coordinates: list,
        fraction: float
    ):

        if not coordinates:
            raise ValueError("Route coordinates are missing")

        distances = [0.0]

        for i in range(1, len(coordinates)):

            segment_distance = self._distance(
                coordinates[i - 1],
                coordinates[i]
            )

            distances.append(
                distances[-1] + segment_distance
            )

        target_distance = distances[-1] * fraction

        for i, distance in enumerate(distances):

            if distance >= target_distance:
                return coordinates[i]

        return coordinates[-1]

    def plan_stops(
        self,
        route: dict,
        stop_interval_hours: float = 3
    ) -> list[dict]:

        duration = route["duration_hours"]
        coordinates = route["route_coordinates"]

        if duration <= 0 or stop_interval_hours <= 0:
            raise ValueError("Invalid travel duration or interval")

        stops = []
        elapsed_hours = stop_interval_hours

        while elapsed_hours < duration:

            fraction = elapsed_hours / duration

            longitude, latitude = self._get_route_point(
                coordinates,
                fraction
            )

            restaurants = self.places.search_nearby(
                latitude,
                longitude,
                "catering.restaurant",
                limit=2
            )

            fuel_stations = self.places.search_nearby(
                latitude,
                longitude,
                "service.vehicle.fuel",
                limit=2
            )

            stops.append({
                "type": "rest_stop",
                "after_hours": elapsed_hours,
                "latitude": latitude,
                "longitude": longitude,
                "restaurants": restaurants,
                "fuel_stations": fuel_stations,
                "is_estimated": True
            })

            elapsed_hours += stop_interval_hours

        return stops
    

    def plan_overnight_stays(
        self,
        route: dict,
        daily_driving_hours: float = 8
    ) -> list[dict]:

        duration = route["duration_hours"]

        if daily_driving_hours <= 0:
            raise ValueError("Invalid daily driving limit")

        if duration <= 18:
            return []

        coordinates = route["route_coordinates"]

        overnight_stops = []
        elapsed_hours = daily_driving_hours

        while elapsed_hours < duration:

            fraction = elapsed_hours / duration

            longitude, latitude = self._get_route_point(
                coordinates,
                fraction
            )

            hotels = self.places.search_nearby(
                latitude,
                longitude,
                "accommodation.hotel",
                radius=10000,
                limit=3
            )

            overnight_stops.append({
                "type": "overnight_stay",
                "after_hours": elapsed_hours,
                "latitude": latitude,
                "longitude": longitude,
                "hotels": hotels,
                "is_estimated": True
            })

            elapsed_hours += daily_driving_hours

        return overnight_stops

