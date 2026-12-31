
import requests

from app.config.settings import GEOAPIFY_API_KEY

if not GEOAPIFY_API_KEY:
    raise ValueError("GEOAPIFY_API_KEY is missing")

url = "https://api.geoapify.com/v1/geocode/search"

params = {
    "text": "Chennai, Tamil Nadu, India",
    "filter": "countrycode:in",
    "limit": 1,
    "apiKey": GEOAPIFY_API_KEY
}

try:
    response = requests.get(
        url,
        params=params,
        timeout=30
    )

    print("Status code:", response.status_code)

    if response.ok:
        data = response.json()
        features = data.get("features", [])

        if features:
            properties = features[0]["properties"]

            print("Location:", properties["formatted"])
            print("Latitude:", properties["lat"])
            print("Longitude:", properties["lon"])

            print("\nAPI connection successful!")
        else:
            print("No location found.")

    else:
        print("API request failed.")
        print(response.text.replace(
            GEOAPIFY_API_KEY, "[REDACTED]"
        ))

except requests.exceptions.Timeout:
    print("API request timed out.")

except requests.exceptions.RequestException:
    print("Network connection failed.")
