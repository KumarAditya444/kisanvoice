 
from intent import contains_keyword


# Supported cities and their regional names

LOCATION_KEYWORDS = {

    "Bengaluru": [
        "bengaluru", "bangalore",
        "बेंगलुरु", "बेंगलूरु", "बैंगलोर",
        "ಬೆಂಗಳೂರು"
    ],

    "Mumbai": [
        "mumbai", "bombay",
        "मुंबई", "मुम्बई",
        "ಮುಂಬೈ"
    ],

    "Delhi": [
        "delhi", "new delhi",
        "दिल्ली", "नई दिल्ली",
        "ದೆಹಲಿ"
    ],

    "Ranchi": [
        "ranchi",
        "रांची", "राँची",
        "ರಾಂಚಿ"
    ],

    "Patna": [
        "patna",
        "पटना",
        "ಪಾಟ್ನಾ"
    ],

    "Pune": [
        "pune",
        "पुणे", "पूणे",
        "ಪುಣೆ"
    ],

    "Hyderabad": [
        "hyderabad",
        "हैदराबाद",
        "ಹೈದರಾಬಾದ್"
    ],

    "Chennai": [
        "chennai", "madras",
        "चेन्नई",
        "ಚೆನ್ನೈ"
    ],

    "Mysuru": [
        "mysuru", "mysore",
        "मैसूर",
        "ಮೈಸೂರು"
    ],

    "Lucknow": [
        "lucknow",
        "लखनऊ",
        "ಲಕ್ನೋ"
    ],

    "Jaipur": [
        "jaipur",
        "जयपुर",
        "ಜೈಪುರ"
    ],

    "Indore": [
        "indore",
        "इंदौर",
        "ಇಂದೋರ್"
    ]

}


# Geographical coordinates of supported cities

CITY_COORDINATES = {

    "Bengaluru": (12.9716, 77.5946),

    "Mumbai": (19.0760, 72.8777),

    "Delhi": (28.6139, 77.2090),

    "Ranchi": (23.3441, 85.3096),

    "Patna": (25.5941, 85.1376),

    "Pune": (18.5204, 73.8567),

    "Hyderabad": (17.3850, 78.4867),

    "Chennai": (13.0827, 80.2707),

    "Mysuru": (12.2958, 76.6394),

    "Lucknow": (26.8467, 80.9462),

    "Jaipur": (26.9124, 75.7873),

    "Indore": (22.7196, 75.8577)

}


# Detect location from the user's question

def detect_location(question):

    question = question.lower().strip()

    for location, keywords in LOCATION_KEYWORDS.items():

        for keyword in keywords:

            if contains_keyword(question, keyword):

                return location

    return None


# Retrieve latitude and longitude of a city

def get_coordinates(location):

    return CITY_COORDINATES.get(location)


# Test location detection

if __name__ == "__main__":

    while True:

        question = input(
            "\nEnter your question (or type exit): "
        )

        if question.lower().strip() == "exit":

            print("Testing completed.")
            break

        location = detect_location(question)

        print("Detected Location:", location)
