import json
from pathlib import Path
from mandi_api import get_live_mandi_price

# Path to the local mandi dataset

DATA_FILE = (
    Path(__file__).resolve().parent
    / "data"
    / "mandi_prices.json"
)


# Load the mandi price dataset

def load_mandi_data():

    with open(DATA_FILE, "r", encoding="utf-8") as file:

        return json.load(file)


# Retrieve crop price for a particular location

def get_sample_mandi_price(crop, location):

    data = load_mandi_data()

    prices = data["prices"]

    # Check whether the location exists

    if location not in prices:

        return None

    # Check whether the crop exists

    if crop not in prices[location]:

        return None

    crop_data = prices[location][crop]

    modal_price = crop_data["modal_price"]

    return {

        "crop": crop,

        "location": location,

        "min_price": crop_data["min_price"],

        "max_price": crop_data["max_price"],

        "modal_price": modal_price,

        "price_per_kg": modal_price / 100,

        "currency": data["currency"],

        "unit": data["unit"],

        "source": data["source"],

        "is_live": data["is_live"]

    }


# Retrieve government prices with sample-data fallback

def get_mandi_price(crop, location):

    # First attempt to retrieve government data

    live_result = get_live_mandi_price(
        crop,
        location
    )

    if live_result is not None:

        return live_result

    # Fallback to local sample dataset

    print("Using sample mandi data.")

    return get_sample_mandi_price(
        crop,
        location
    )


# Test mandi price functionality

if __name__ == "__main__":

    while True:

        crop = input(
            "\nEnter crop (or type exit): "
        ).lower().strip()

        if crop == "exit":
            break

        location = input(
            "Enter location: "
        ).strip().title()

        result = get_mandi_price(crop, location)

        if result:

            print(json.dumps(result, indent=4))

        else:

            print("Market price data not available.")
