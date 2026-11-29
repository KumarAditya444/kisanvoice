
import os
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

API_URL = (
    "https://api.data.gov.in/resource/"
    "9ef84268-d588-465a-a308-a864a43d0070"
)

# Map supported cities to states and districts

LOCATION_MAPPING = {
    "Bengaluru": ("Karnataka", "Bangalore"),
    "Ranchi": ("Jharkhand", "Ranchi"),
    "Mumbai": ("Maharashtra", "Mumbai"),
    "Delhi": ("Delhi", "Delhi"),
    "Patna": ("Bihar", "Patna"),
    "Pune": ("Maharashtra", "Pune"),
    "Hyderabad": ("Telangana", "Hyderabad"),
    "Chennai": ("Tamil Nadu", "Chennai"),
    "Mysuru": ("Karnataka", "Mysore"),
    "Lucknow": ("Uttar Pradesh", "Lucknow"),
    "Jaipur": ("Rajasthan", "Jaipur"),
    "Indore": ("Madhya Pradesh", "Indore")
}


def get_live_mandi_price(crop, location):

    api_key = os.getenv("MANDI_API_KEY")

    # No API key configured
    if not api_key:
        return None

    # Unsupported location
    if location not in LOCATION_MAPPING:
        return None

    state, district = LOCATION_MAPPING[location]

    params = {
        "api-key": api_key,
        "format": "json",
        "limit": 100,
        "filters[state]": state,
        "filters[district]": district,
        "filters[commodity]": crop.title()
    }

    try:

        response = requests.get(
            API_URL,
            params=params,
            timeout=(3, 5)
        )

        if response.status_code != 200:
            print("Mandi API status:", response.status_code)
            return None

        data = response.json()

        records = data.get("records", [])

        if not records:
            return None

        # Select the latest reported record
        record = max(
            records,
            key=lambda item: datetime.strptime(
                item["arrival_date"],
                "%d/%m/%Y"
            )
        )

        min_price = float(record["min_price"])
        max_price = float(record["max_price"])
        modal_price = float(record["modal_price"])

        if not 0 <= min_price <= modal_price <= max_price:
            return None

        return {
            "crop": crop,
            "location": location,
            "market": record["market"],
            "min_price": min_price,
            "max_price": max_price,
            "modal_price": modal_price,
            "price_per_kg": modal_price / 100,
            "arrival_date": record["arrival_date"],
            "currency": "INR",
            "unit": "quintal",
            "source": "AGMARKNET via Data.gov.in",
            "is_live": True
        }

    except requests.exceptions.RequestException as e:

        print("Mandi API unavailable:", type(e).__name__)

        return None

    except (KeyError, ValueError, TypeError):

        print("Invalid mandi API response.")

        return None


# Test the module

if __name__ == "__main__":

    result = get_live_mandi_price(
        "tomato",
        "Bengaluru"
    )

    if result:
        print(result)

    else:
        print("Live mandi data unavailable.")
