
import requests
import json

API_URL = "https://api.open-meteo.com/v1/forecast"

params = {

    "latitude": 12.9716,

    "longitude": 77.5946,

    "current": (
        "temperature_2m,"
        "relative_humidity_2m,"
        "precipitation,"
        "weather_code,"
        "wind_speed_10m"
    ),

    "daily": (
        "temperature_2m_max,"
        "temperature_2m_min,"
        "precipitation_probability_max"
    ),

    "timezone": "Asia/Kolkata",

    "forecast_days": 2

}

try:

    response = requests.get(
        API_URL,
        params=params,
        timeout=10
    )

    print("Status Code:", response.status_code)

    if response.status_code == 200:

        data = response.json()

        print("\nWeather API Response:\n")

        print(json.dumps(data, indent=4))

    else:

        print("Weather API request failed.")

except requests.exceptions.RequestException as e:

    print("Unable to connect to the weather API.")

    print("Error Type:", type(e).__name__)

    print("Error Details:", str(e))
