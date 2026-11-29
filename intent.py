
import re


# Keywords for different agricultural intents

INTENT_KEYWORDS = {

    "market_price": [
        "price", "rate", "mandi", "cost",
        "भाव", "कीमत", "दाम", "मंडी",
        "bhav", "bhaav", "daam", "kimat",
        "ಬೆಲೆ", "ದರ"
    ],

    "weather": [
        "weather", "rain", "temperature",
        "forecast", "humidity",
        "मौसम", "बारिश", "तापमान",
        "mausam", "barish", "baarish",
        "ಹವಾಮಾನ", "ಮಳೆ"
    ],

    "crop_guidance": [
        "grow", "cultivation", "fertilizer",
        "disease", "pest", "irrigation",
        "खेती", "उर्वरक", "बीमारी", "सिंचाई",
        "kheti", "khad", "sinchai",
        "ಕೃಷಿ", "ಗೊಬ್ಬರ", "ರೋಗ"
    ],

    "government_scheme": [
        "scheme", "subsidy", "pm kisan",
        "yojana", "government",
        "योजना", "सब्सिडी", "सरकार",
        "यೋಜನೆ", "ಯೋಜನೆ", "ಸಹಾಯಧನ"
    ]

}


# Supported crops and their regional names

CROP_KEYWORDS = {

    "tomato": [
        "tomato", "tomatoes",
        "टमाटर", "tamatar", "ಟೊಮೆಟೊ"
    ],

    "onion": [
        "onion", "onions",
        "प्याज", "प्याज़",
        "pyaj", "pyaaz", "pyaz", "ಈರುಳ್ಳಿ"
    ],

    "potato": [
        "potato", "potatoes",
        "आलू", "aloo", "ಆಲೂಗಡ್ಡೆ"
    ],

    "wheat": [
        "wheat", "गेहूं", "गेहूँ",
        "gehu", "ಗೋಧಿ"
    ],

    "rice": [
        "rice", "paddy",
        "चावल", "धान",
        "chawal", "dhan", "ಅಕ್ಕಿ", "ಭತ್ತ"
    ],

    "maize": [
        "maize", "corn",
        "मक्का", "makka", "ಮೆಕ್ಕೆಜೋಳ"
    ]

}


# Keywords for detecting forecast period

DAY_KEYWORDS = {

    "tomorrow": [
        "tomorrow",
        "कल",
        "kal",
        "ನಾಳೆ"
    ],

    "today": [
        "today",
        "आज",
        "aaj",
        "ಇಂದು",
        "ಇವತ್ತು"
    ]

}


# Keywords for crop guidance topics

TOPIC_KEYWORDS = {

    "soil": [
        "soil",
        "land",
        "mitti",
        "मिट्टी",
        "मृदा",
        "ಮಣ್ಣು"
    ],

    "temperature": [
        "temperature",
        "climate",
        "growing conditions",
        "तापमान",
        "जलवायु",
        "tapman",
        "ತಾಪಮಾನ",
        "ಹವಾಮಾನ"
    ],

    "irrigation": [
        "irrigation",
        "water",
        "watering",
        "सिंचाई",
        "पानी",
        "pani",
        "sinchai",
        "ನೀರಾವರಿ",
        "ನೀರು"
    ],

    "fertilizer": [
        "fertilizer",
        "fertilizers",
        "manure",
        "compost",
        "nutrients",
        "खाद",
        "उर्वरक",
        "khad",
        "गೊಬ್ಬर",
        "ಗೊಬ್ಬರ"
    ],

    "disease": [
        "disease",
        "diseases",
        "pest",
        "pests",
        "infection",
        "बीमारी",
        "रोग",
        "कीट",
        "bimari",
        "rog",
        "ರೋಗ",
        "ಕೀಟ"
    ]

}


# Check whether a keyword exists in the question

def contains_keyword(question, keyword):

    if keyword.isascii():
        pattern = r"\b" + re.escape(keyword) + r"\b"
        return re.search(pattern, question) is not None

    return keyword in question


# Detect the user's intent

def detect_intent(question):

    question = question.lower().strip()

    for intent, keywords in INTENT_KEYWORDS.items():

        for keyword in keywords:

            if contains_keyword(question, keyword):
                return intent

    return "unknown"


# Detect the crop mentioned by the user

def detect_crop(question):

    question = question.lower().strip()

    for crop, keywords in CROP_KEYWORDS.items():

        for keyword in keywords:

            if contains_keyword(question, keyword):
                return crop

    return None


# Detect requested forecast period

def detect_day(question):

    question = question.lower().strip()

    for day, keywords in DAY_KEYWORDS.items():

        for keyword in keywords:

            if contains_keyword(question, keyword):

                return day

    return None


# Detect crop guidance topic

def detect_topic(question):

    question = question.lower().strip()

    for topic, keywords in TOPIC_KEYWORDS.items():

        for keyword in keywords:

            if contains_keyword(question, keyword):

                return topic

    return None

# Test the functionality

if __name__ == "__main__":

    while True:

        question = input("\nEnter your question (or type exit): ")

        if question.lower().strip() == "exit":
            print("Testing completed.")
            break

        intent = detect_intent(question)
        crop = detect_crop(question)

        print("Detected Intent:", intent)
        print("Detected Crop:", crop)
