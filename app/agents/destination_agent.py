
from app.tools.destination import DestinationTool


def destination_agent(state: dict) -> dict:

    try:

        request = state["trip_request"]

        tool = DestinationTool()

        result = tool.get_destination_info(
            destination=request["destination"],
            radius=10000,
            limit=5
        )

        hotels = [
            {**hotel, "accommodation_type": "hotel"}
            for hotel in result["hotels"]
        ]

        hostels = [
            {**hostel, "accommodation_type": "hostel"}
            for hostel in result["hostels"]
        ]

        attractions = (
            result["attractions"]
            + result["museums"]
            + result["parks"]
        )

        return {
            "hotel_data": hotels + hostels,
            "food_data": result["restaurants"],
            "attractions": attractions,
            "errors": result["errors"]
        }

    except Exception as error:

        return {
            "hotel_data": [],
            "food_data": [],
            "attractions": [],
            "errors": [
                f"Destination agent: {error}"
            ]
        }
