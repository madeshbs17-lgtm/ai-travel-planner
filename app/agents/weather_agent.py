
from app.tools.weather import WeatherTool


def weather_agent(state: dict) -> dict:

    try:

        request = state["trip_request"]

        tool = WeatherTool()

        result = tool.get_forecast(
            destination=request["destination"],
            start_date=str(request["start_date"]),
            end_date=str(request["end_date"])
        )

        errors = []

        if result["status"] == "unavailable":

            errors.append(
                "Weather forecast unavailable for trip dates"
            )

        elif result["status"] == "partial":

            errors.append(
                "Weather forecast covers only part of the trip"
            )

        return {
            "weather_data": result["weather"],
            "errors": errors
        }

    except Exception as error:

        return {
            "weather_data": [],
            "errors": [
                f"Weather agent: {error}"
            ]
        }
