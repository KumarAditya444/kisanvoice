
import requests
import json

from location import get_coordinates


API_URL = "https://api.open-meteo.com/v1/forecast"


# Multilingual weather condition descriptions

WEATHER_CONDITIONS = {

    0: ("Clear sky", "साफ आसमान", "ಸ್ವಚ್ಛ ಆಕಾಶ"),

    1: ("Mainly clear", "अधिकतर साफ आसमान", "ಬಹುತೇಕ ಸ್ವಚ್ಛ ಆಕಾಶ"),

    2: ("Partly cloudy", "आंशिक रूप से बादल", "ಭಾಗಶಃ ಮೋಡ"),

    3: ("Overcast", "पूरी तरह बादल", "ಸಂಪೂರ್ಣ ಮೋಡ ಕವಿದ ವಾತಾವರಣ"),

    45: ("Fog", "कोहरा", "ಮಂಜು"),

    48: ("Freezing fog", "जमाव वाला कोहरा", "ಹಿಮಗಟ್ಟುವ ಮಂಜು"),

    51: ("Light drizzle", "हल्की बूंदाबांदी", "ಲಘು ತುಂತುರು ಮಳೆ"),

    53: ("Moderate drizzle", "मध्यम बूंदाबांदी", "ಮಧ್ಯಮ ತುಂತುರು ಮಳೆ"),

    55: ("Heavy drizzle", "तेज बूंदाबांदी", "ದಟ್ಟ ತುಂತುರು ಮಳೆ"),

    56: ("Light freezing drizzle", "हल्की जमने वाली बूंदाबांदी", "ಲಘು ಹಿಮಗಟ್ಟುವ ತುಂತುರು ಮಳೆ"),

    57: ("Heavy freezing drizzle", "तेज जमने वाली बूंदाबांदी", "ದಟ್ಟ ಹಿಮಗಟ್ಟುವ ತುಂತುರು ಮಳೆ"),

    61: ("Light rain", "हल्की बारिश", "ಲಘು ಮಳೆ"),

    63: ("Moderate rain", "मध्यम बारिश", "ಮಧ್ಯಮ ಮಳೆ"),

    65: ("Heavy rain", "भारी बारिश", "ಭಾರಿ ಮಳೆ"),

    66: ("Light freezing rain", "हल्की जमने वाली बारिश", "ಲಘು ಹಿಮಗಟ್ಟುವ ಮಳೆ"),

    67: ("Heavy freezing rain", "भारी जमने वाली बारिश", "ಭಾರಿ ಹಿಮಗಟ್ಟುವ ಮಳೆ"),

    71: ("Light snowfall", "हल्की बर्फबारी", "ಲಘು ಹಿಮಪಾತ"),

    73: ("Moderate snowfall", "मध्यम बर्फबारी", "ಮಧ್ಯಮ ಹಿಮಪಾತ"),

    75: ("Heavy snowfall", "भारी बर्फबारी", "ಭಾರಿ ಹಿಮಪಾತ"),

    77: ("Snow grains", "बर्फ के छोटे कण", "ಹಿಮದ ಕಣಗಳು"),

    80: ("Light rain showers", "हल्की बारिश की बौछारें", "ಲಘು ಮಳೆಯ ಸುರಿತ"),

    81: ("Moderate rain showers", "मध्यम बारिश की बौछारें", "ಮಧ್ಯಮ ಮಳೆಯ ಸುರಿತ"),

    82: ("Heavy rain showers", "भारी बारिश की बौछारें", "ಭಾರಿ ಮಳೆಯ ಸುರಿತ"),

    85: ("Light snow showers", "हल्की बर्फ की बौछारें", "ಲಘು ಹಿಮದ ಸುರಿತ"),

    86: ("Heavy snow showers", "भारी बर्फ की बौछारें", "ಭಾರಿ ಹಿಮದ ಸುರಿತ"),

    95: ("Thunderstorm", "गरज के साथ तूफान", "ಗುಡುಗು ಸಹಿತ ಬಿರುಗಾಳಿ"),

    96: ("Thunderstorm with slight hail", "गरज के साथ हल्की ओलावृष्टि", "ಲಘು ಆಲಿಕಲ್ಲು ಸಹಿತ ಗುಡುಗು"),

    99: ("Thunderstorm with heavy hail", "गरज के साथ भारी ओलावृष्टि", "ಭಾರಿ ಆಲಿಕಲ್ಲು ಸಹಿತ ಗುಡುಗು")

}


# Convert weather code into a multilingual description

def get_weather_description(weather_code, language="en-IN"):

    language_index = {

        "en-IN": 0,

        "hi-IN": 1,

        "kn-IN": 2

    }

    index = language_index.get(language, 0)

    descriptions = WEATHER_CONDITIONS.get(

        weather_code,

        (
            "Unknown weather condition",
            "अज्ञात मौसम की स्थिति",
            "ಅಜ್ಞಾತ ಹವಾಮಾನ ಸ್ಥಿತಿ"
        )

    )

    return descriptions[index]

# Retrieve weather information

def get_weather(location):

    coordinates = get_coordinates(location)

    # Handle unsupported locations

    if coordinates is None:

        return None

    latitude, longitude = coordinates

    params = {

        "latitude": latitude,

        "longitude": longitude,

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
            timeout=(3, 5)
        )

        response.raise_for_status()

        data = response.json()

        current = data["current"]

        daily = data["daily"]

        return {

            "location": location,

            "current": {

                "time": current["time"],

                "temperature": current["temperature_2m"],

                "humidity": current["relative_humidity_2m"],

                "precipitation": current["precipitation"],

                "weather_code": current["weather_code"],

                "wind_speed": current["wind_speed_10m"]

            },

            "today": {

                "date": daily["time"][0],

                "max_temperature": daily["temperature_2m_max"][0],

                "min_temperature": daily["temperature_2m_min"][0],

                "rain_probability": daily["precipitation_probability_max"][0]

            },

            "tomorrow": {

                "date": daily["time"][1],

                "max_temperature": daily["temperature_2m_max"][1],

                "min_temperature": daily["temperature_2m_min"][1],

                "rain_probability": daily["precipitation_probability_max"][1]

            },

            "source": "Open-Meteo"

        }

    except requests.exceptions.RequestException as e:

        print("Weather API unavailable:", type(e).__name__)

        return None

    except (KeyError, TypeError, IndexError, ValueError):

        print("Invalid weather API response.")

        return None


# Test weather functionality

if __name__ == "__main__":

    while True:

        location = input(
            "\nEnter city (or type exit): "
        ).strip().title()

        if location.lower() == "exit":

            break

        result = get_weather(location)

        if result:

            print(json.dumps(result, indent=4))

        else:

            print("Weather information is unavailable.")
