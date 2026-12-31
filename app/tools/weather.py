
import requests
from datetime import date, timedelta

from app.tools.maps import MapsTool
from app.config.settings import (
    OPEN_METEO_BASE_URL,
    REQUEST_TIMEOUT
)


class WeatherTool:

    WEATHER_CODES = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        56: "Light freezing drizzle",
        57: "Dense freezing drizzle",
        61: "Light rain",
        63: "Moderate rain",
        65: "Heavy rain",
        66: "Light freezing rain",
        67: "Heavy freezing rain",
        71: "Light snowfall",
        73: "Moderate snowfall",
        75: "Heavy snowfall",
        77: "Snow grains",
        80: "Light rain showers",
        81: "Moderate rain showers",
        82: "Heavy rain showers",
        85: "Light snow showers",
        86: "Heavy snow showers",
        95: "Thunderstorm",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail"
    }

    def __init__(self):
        self.maps = MapsTool()

    def get_forecast(
        self,
        destination: str,
        start_date: str,
        end_date: str
    ) -> dict:

        start = date.fromisoformat(start_date)
        end = date.fromisoformat(end_date)

        today = date.today()
        forecast_limit = today + timedelta(days=15)

        if start < today:
            raise ValueError("Start date cannot be in the past")

        if end < start:
            raise ValueError("Invalid date range")

        if start > forecast_limit:
            return {
                "destination": destination,
                "status": "unavailable",
                "message": "Trip is outside the forecast range",
                "weather": []
            }

        actual_end = min(end, forecast_limit)

        location = self.maps.geocode(destination)

        url = f"{OPEN_METEO_BASE_URL}/forecast"

        params = {
            "latitude": location["latitude"],
            "longitude": location["longitude"],
            "daily": ",".join([
                "temperature_2m_max",
                "temperature_2m_min",
                "precipitation_probability_max",
                "weather_code",
                "wind_speed_10m_max"
            ]),
            "start_date": start.isoformat(),
            "end_date": actual_end.isoformat(),
            "timezone": "Asia/Kolkata",
        }

        response = requests.get(
            url,
            params=params,
            timeout=REQUEST_TIMEOUT
        )

        if not response.ok:
            print("Status code:", response.status_code)
            print("API response:", response.text)

        response.raise_for_status()

        data = response.json()["daily"]

        weather = []

        for i, day in enumerate(data["time"]):

            code = data["weather_code"][i]

            weather.append({
                "date": day,
                "min_temperature":
                    data["temperature_2m_min"][i],
                "max_temperature":
                    data["temperature_2m_max"][i],
                "rain_probability":
                    data["precipitation_probability_max"][i],
                "condition": self.WEATHER_CODES.get(
                    code, "Unknown"
                ),
                "wind_speed":
                    data["wind_speed_10m_max"][i],
                "data_type": "forecast"
            })

        return {
            "destination": location["resolved_name"],
            "status": (
                "partial" if end > actual_end
                else "completed"
            ),
            "source": "Open-Meteo",
            "weather": weather
        }
