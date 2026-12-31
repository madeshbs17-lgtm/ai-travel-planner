
import requests

from app.config.settings import (
    GEOAPIFY_API_KEY,
    GEOAPIFY_BASE_URL,
    REQUEST_TIMEOUT
)


class MapsTool:

    def __init__(self):

        if not GEOAPIFY_API_KEY:
            raise ValueError("GEOAPIFY_API_KEY is missing")

        self.api_key = GEOAPIFY_API_KEY
        self.base_url = GEOAPIFY_BASE_URL

    def _get(self, endpoint: str, params: dict) -> dict:

        params = {
            **params,
            "apiKey": self.api_key
        }

        try:
            response = requests.get(
                f"{self.base_url}{endpoint}",
                params=params,
                timeout=REQUEST_TIMEOUT
            )

        except requests.exceptions.RequestException:
            raise RuntimeError(
                "Geoapify network request failed"
            ) from None

        if not response.ok:
            message = response.text.replace(
                self.api_key, "[REDACTED]"
            )

            raise RuntimeError(
                f"Geoapify error {response.status_code}: "
                f"{message}"
            )

        return response.json()

    def geocode(self, location: str) -> dict:

        data = self._get(
            "/v1/geocode/search",
            {
                "text": location,
                "filter": "countrycode:in",
                "limit": 1
            }
        )

        features = data.get("features", [])

        if not features:
            raise ValueError(
                f"Location not found: {location}"
            )

        properties = features[0]["properties"]

        return {
            "location": location,
            "resolved_name": properties["formatted"],
            "latitude": properties["lat"],
            "longitude": properties["lon"]
        }

    def get_route(
        self,
        origin: str,
        destination: str
    ) -> dict:

        origin_data = self.geocode(origin)
        destination_data = self.geocode(destination)

        waypoints = (
            f"{origin_data['latitude']},"
            f"{origin_data['longitude']}|"
            f"{destination_data['latitude']},"
            f"{destination_data['longitude']}"
        )

        data = self._get(
            "/v1/routing",
            {
                "waypoints": waypoints,
                "mode": "drive"
            }
        )

        features = data.get("features", [])

        if not features:
            raise ValueError("No driving route found")

        route = features[0]
        properties = route["properties"]

        geometry = route["geometry"]

        if geometry["type"] == "MultiLineString":
            coordinates = [
                point
                for segment in geometry["coordinates"]
                for point in segment
            ]

        elif geometry["type"] == "LineString":
            coordinates = geometry["coordinates"]

        else:
            raise ValueError("Unsupported route geometry")

        return {
            "origin": origin_data,
            "destination": destination_data,

            "distance_km": round(
                properties["distance"] / 1000, 2
            ),

            "duration_hours": round(
                properties["time"] / 3600, 2
            ),

            "route_coordinates": coordinates,

            "source": "Geoapify"
        }
