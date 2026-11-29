
import json
from pathlib import Path


# Path to the crop guidance dataset

DATA_FILE = (
    Path(__file__).resolve().parent
    / "data"
    / "crop_guidance.json"
)


# Load crop guidance data

def load_crop_data():

    with open(DATA_FILE, "r", encoding="utf-8") as file:

        return json.load(file)


# Retrieve crop guidance

def get_crop_guidance(crop, language="en-IN", topic=None):

    try:

        data = load_crop_data()

    except (OSError, ValueError):

        return None

    crops = data["crops"]

    # Check whether the crop exists

    if crop not in crops:

        return None

    crop_data = crops[crop]

    # Check whether the language exists

    if language not in crop_data:

        language = "en-IN"

    guidance = crop_data.get(language, {})

    # Return guidance for a specific topic

    if topic is not None:

        return guidance.get(topic)

    # Return complete crop guidance

    return " ".join(guidance.values()) or None


# Test crop guidance system

if __name__ == "__main__":

    while True:

        crop = input(
            "\nEnter crop (or type exit): "
        ).lower().strip()

        if crop == "exit":

            print("Testing completed.")

            break

        language = input(
            "Enter language (en-IN/hi-IN/kn-IN): "
        ).strip()

        topic = input(
            "Enter topic (or press Enter for all): "
        ).lower().strip()

        if not topic:

            topic = None

        result = get_crop_guidance(
            crop, language, topic
        )

        if result:

            print("\nCrop Guidance:")

            print(result)

        else:

            print("Crop guidance is unavailable.")
