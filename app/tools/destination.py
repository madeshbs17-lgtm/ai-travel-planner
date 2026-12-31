
from app.tools.places import PlacesTool


class DestinationTool:

    def __init__(self):
        self.places = PlacesTool()

    def get_destination_info(
        self,
        destination: str,
        radius: int = 10000,
        limit: int = 5
    ) -> dict:

        location = self.places.geocode(destination)

        latitude = location["latitude"]
        longitude = location["longitude"]

        categories = {
            "hotels": "accommodation.hotel",
            "hostels": "accommodation.hostel",
            "restaurants": "catering.restaurant",
            "attractions": "tourism.attraction",
            "museums": "entertainment.museum",
            "parks": "leisure.park"
        }

        results = {}
        errors = []

        for name, category in categories.items():

            try:
                results[name] = self.places.search_nearby(
                    latitude=latitude,
                    longitude=longitude,
                    category=category,
                    radius=radius,
                    limit=limit
                )

            except Exception as error:

                results[name] = []

                errors.append(
                    f"{name}: {error}"
                )

        if len(errors) == len(categories):
            status = "failed"

        elif errors:
            status = "partial"

        else:
            status = "completed"

        return {
            "destination": location["resolved_name"],
            "latitude": latitude,
            "longitude": longitude,
            **results,
            "errors": errors,
            "status": status,
            "source": "Geoapify"
        }
