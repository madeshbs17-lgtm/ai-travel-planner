
import requests

from app.config.settings import (
    GEOAPIFY_API_KEY,
    GEOAPIFY_BASE_URL,
    REQUEST_TIMEOUT
)

url = f"{GEOAPIFY_BASE_URL}/v1/routing"

params = {
    "waypoints": "13.0827,80.2707|11.4102,76.6950",
    "mode": "drive",
    "apiKey": GEOAPIFY_API_KEY
}

response = requests.get(
    url,
    params=params,
    timeout=REQUEST_TIMEOUT
)

print("Status code:", response.status_code)

if response.ok:
    data = response.json()

    route = data["features"][0]
    properties = route["properties"]

    print("Distance:", properties["distance"] / 1000, "km")
    print("Duration:", properties["time"] / 3600, "hours")
    print("Routing API working successfully!")

else:
    print(response.text.replace(
        GEOAPIFY_API_KEY, "[REDACTED]"
    ))
