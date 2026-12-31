
from datetime import date, timedelta

from app.tools.weather import WeatherTool

weather_tool = WeatherTool()

start = date.today() + timedelta(days=1)
end = start + timedelta(days=3)

result = weather_tool.get_forecast(
    destination="Ooty, Tamil Nadu",
    start_date=start.isoformat(),
    end_date=end.isoformat()
)

print("\n========== WEATHER TEST ==========\n")

print("Destination:", result["destination"])
print("Status:", result["status"])
print("Source:", result.get("source"))

for day in result["weather"]:

    print("\nDate:", day["date"])
    print("Condition:", day["condition"])
    print("Min temperature:", day["min_temperature"], "°C")
    print("Max temperature:", day["max_temperature"], "°C")
    print("Rain probability:", day["rain_probability"], "%")
    print("Wind speed:", day["wind_speed"], "km/h")

    print("-" * 40)
