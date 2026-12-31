
from app.tools.maps import MapsTool


class PlacesTool(MapsTool):

    def search_nearby(
        self,
        latitude: float,
        longitude: float,
        category: str,
        radius: int = 5000,
        limit: int = 3
    ) -> list[dict]:

        data = self._get(
            "/v2/places",
            {
                "categories": category,
                "filter": (
                    f"circle:{longitude},"
                    f"{latitude},{radius}"
                ),
                "bias": (
                    f"proximity:{longitude},"
                    f"{latitude}"
                ),
                "limit": limit
            }
        )

        places = []

        for feature in data.get("features", []):

            properties = feature["properties"]

            places.append({
                "name": properties.get(
                    "name", "Unnamed place"
                ),
                "address": properties.get("formatted"),
                "latitude": properties.get("lat"),
                "longitude": properties.get("lon"),
                "category": category,
                "distance_m": properties.get("distance"),
                "source": "Geoapify"
            })

        return places
