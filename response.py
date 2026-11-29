from mandi import get_mandi_price
from weather import get_weather, get_weather_description
from crop_guidance import get_crop_guidance
# Regional names of supported crops

CROP_NAMES = {

    "tomato": {
        "en-IN": "tomato",
        "hi-IN": "टमाटर",
        "kn-IN": "ಟೊಮೆಟೊ"
    },

    "onion": {
        "en-IN": "onion",
        "hi-IN": "प्याज",
        "kn-IN": "ಈರುಳ್ಳಿ"
    },

    "potato": {
        "en-IN": "potato",
        "hi-IN": "आलू",
        "kn-IN": "ಆಲೂಗಡ್ಡೆ"
    },

    "wheat": {
        "en-IN": "wheat",
        "hi-IN": "गेहूं",
        "kn-IN": "ಗೋಧಿ"
    },

    "rice": {
        "en-IN": "rice",
        "hi-IN": "चावल",
        "kn-IN": "ಅಕ್ಕಿ"
    },

    "maize": {
        "en-IN": "maize",
        "hi-IN": "मक्का",
        "kn-IN": "ಮೆಕ್ಕೆಜೋಳ"
    }

}


# Multilingual response templates

RESPONSES = {

    "en-IN": {

        "market_price":
            "Which city or mandi would you like to check the price of {crop} in?",

        "missing_crop":
            "Which crop price would you like to know?",

        "weather":
            "Please tell me your city or village for weather information.",

        "crop_guidance":
            "What would you like to know about growing {crop}?",

        "missing_guidance_crop":
            "Which crop would you like guidance about?",

        "government_scheme":
            "Which agricultural government scheme would you like to know about?",

        "unknown":
            "Please ask me about crop prices, weather, farming or government schemes."

    },

    "hi-IN": {

        "market_price":
            "आप किस शहर या मंडी में {crop} का भाव जानना चाहते हैं?",

        "missing_crop":
            "आप किस फसल का भाव जानना चाहते हैं?",

        "weather":
            "मौसम की जानकारी के लिए अपने शहर या गांव का नाम बताएं।",

        "crop_guidance":
            "आप {crop} की खेती के बारे में क्या जानना चाहते हैं?",

        "missing_guidance_crop":
            "आप किस फसल के बारे में जानकारी चाहते हैं?",

        "government_scheme":
            "आप किस कृषि सरकारी योजना के बारे में जानना चाहते हैं?",

        "unknown":
            "कृपया फसल के भाव, मौसम, खेती या सरकारी योजनाओं के बारे में पूछें।"

    },

    "kn-IN": {

        "market_price":
            "ಯಾವ ನಗರ ಅಥವಾ ಮಾರುಕಟ್ಟೆಯಲ್ಲಿ {crop} ಬೆಲೆ ತಿಳಿಯಲು ಬಯಸುತ್ತೀರಿ?",

        "missing_crop":
            "ಯಾವ ಬೆಳೆಯ ಬೆಲೆ ತಿಳಿಯಲು ಬಯಸುತ್ತೀರಿ?",

        "weather":
            "ಹವಾಮಾನ ಮಾಹಿತಿಗಾಗಿ ನಿಮ್ಮ ನಗರ ಅಥವಾ ಗ್ರಾಮದ ಹೆಸರು ತಿಳಿಸಿ.",

        "crop_guidance":
            "{crop} ಬೆಳೆಯುವ ಬಗ್ಗೆ ನೀವು ಏನು ತಿಳಿಯಲು ಬಯಸುತ್ತೀರಿ?",

        "missing_guidance_crop":
            "ಯಾವ ಬೆಳೆಯ ಬಗ್ಗೆ ಮಾಹಿತಿ ಬೇಕು?",

        "government_scheme":
            "ಯಾವ ಕೃಷಿ ಸರ್ಕಾರಿ ಯೋಜನೆಯ ಬಗ್ಗೆ ತಿಳಿಯಲು ಬಯಸುತ್ತೀರಿ?",

        "unknown":
            "ಬೆಳೆ ಬೆಲೆ, ಹವಾಮಾನ, ಕೃಷಿ ಅಥವಾ ಸರ್ಕಾರಿ ಯೋಜನೆಗಳ ಬಗ್ಗೆ ಕೇಳಿ."

    }

}


# Generate multilingual mandi price response

def generate_mandi_response(crop, location, language):

    result = get_mandi_price(crop, location)

    crop_name = CROP_NAMES.get(crop, {}).get(
        language, crop
    )

    # Handle unavailable market data

    if result is None:

        messages = {

            "en-IN":
                f"Market price data for {crop_name} in {location} is currently unavailable.",

            "hi-IN":
                f"{location} में {crop_name} के भाव की जानकारी अभी उपलब्ध नहीं है।",

            "kn-IN":
                f"{location} ನಲ್ಲಿ {crop_name} ಬೆಲೆಯ ಮಾಹಿತಿ ಸದ್ಯ ಲಭ್ಯವಿಲ್ಲ."

        }

        return messages[language]

    # Extract price information

    min_price = result["min_price"]

    max_price = result["max_price"]

    modal_price = result["modal_price"]

    price_per_kg = result["price_per_kg"]


    # Generate response for government-reported data

    if result["is_live"]:

        market = result["market"]

        arrival_date = result["arrival_date"]

        source = result["source"]

        live_messages = {

            "en-IN": (
                f"According to {source}, the reported price "
                f"of {crop_name} in {market} market, "
                f"{location}, ranges from {min_price:g} "
                f"to {max_price:g} rupees per quintal. "
                f"The modal price is {modal_price:g} rupees "
                f"per quintal, approximately "
                f"{price_per_kg:g} rupees per kilogram. "
                f"The reporting date is {arrival_date}."
            ),

            "hi-IN": (
                f"सरकारी मंडी डेटा के अनुसार, "
                f"{location} की {market} मंडी में "
                f"{crop_name} का न्यूनतम भाव "
                f"{min_price:g} रुपये और अधिकतम भाव "
                f"{max_price:g} रुपये प्रति क्विंटल है। "
                f"सामान्य भाव {modal_price:g} रुपये प्रति क्विंटल है, "
                f"यानी लगभग {price_per_kg:g} रुपये प्रति किलो। "
                f"डेटा की तारीख {arrival_date} है। "
                f"स्रोत एगमार्कनेट है।"
            ),

            "kn-IN": (
                f"ಸರ್ಕಾರಿ ಮಾರುಕಟ್ಟೆ ಮಾಹಿತಿಯ ಪ್ರಕಾರ, "
                f"{location} ನ {market} ಮಾರುಕಟ್ಟೆಯಲ್ಲಿ "
                f"{crop_name} ಕನಿಷ್ಠ ಬೆಲೆ "
                f"{min_price:g} ರೂಪಾಯಿ ಮತ್ತು ಗರಿಷ್ಠ ಬೆಲೆ "
                f"{max_price:g} ರೂಪಾಯಿ ಪ್ರತಿ ಕ್ವಿಂಟಲ್. "
                f"ಸಾಮಾನ್ಯ ಬೆಲೆ {modal_price:g} ರೂಪಾಯಿ ಪ್ರತಿ ಕ್ವಿಂಟಲ್, "
                f"ಅಂದರೆ ಪ್ರತಿ ಕೆಜಿಗೆ ಸುಮಾರು "
                f"{price_per_kg:g} ರೂಪಾಯಿ. "
                f"ಮಾಹಿತಿಯ ದಿನಾಂಕ {arrival_date}. "
                f"ಮೂಲ ಆಗ್ಮಾರ್ಕ್‌ನೆಟ್."
            )

        }

        return live_messages[language]


    # Generate response in the selected language

    messages = {

        "en-IN": (
            f"According to sample data, the price of "
            f"{crop_name} in {location} ranges from "
            f"{min_price} to {max_price} rupees per quintal. "
            f"The modal price is {modal_price} rupees "
            f"per quintal, approximately "
            f"{price_per_kg:g} rupees per kilogram. "
            f"This is demonstration data, not live market prices. "
            f"Do not use these sample prices for selling decisions."
        ),

        "hi-IN": (
            f"नमूना डेटा के अनुसार, {location} में "
            f"{crop_name} का न्यूनतम भाव {min_price} रुपये "
            f"और अधिकतम भाव {max_price} रुपये प्रति क्विंटल है। "
            f"सामान्य भाव {modal_price} रुपये प्रति क्विंटल है, "
            f"यानी लगभग {price_per_kg:g} रुपये प्रति किलो। "
            f"यह केवल नमूना डेटा है, लाइव मंडी भाव नहीं है। "
            f"इन भावों के आधार पर फसल बेचने का निर्णय न लें।"
        ),

        "kn-IN": (
            f"ಮಾದರಿ ಮಾಹಿತಿಯ ಪ್ರಕಾರ, {location} ನಲ್ಲಿ "
            f"{crop_name} ಕನಿಷ್ಠ ಬೆಲೆ {min_price} ರೂಪಾಯಿ "
            f"ಮತ್ತು ಗರಿಷ್ಠ ಬೆಲೆ {max_price} ರೂಪಾಯಿ ಪ್ರತಿ ಕ್ವಿಂಟಲ್. "
            f"ಸಾಮಾನ್ಯ ಬೆಲೆ {modal_price} ರೂಪಾಯಿ ಪ್ರತಿ ಕ್ವಿಂಟಲ್, "
            f"ಅಂದರೆ ಪ್ರತಿ ಕೆಜಿಗೆ ಸುಮಾರು {price_per_kg:g} ರೂಪಾಯಿ. "
            f"ಇದು ಮಾದರಿ ಮಾಹಿತಿ ಮಾತ್ರ, ನೇರ ಮಾರುಕಟ್ಟೆ ಬೆಲೆ ಅಲ್ಲ. "
            f"ಈ ಬೆಲೆಗಳ ಆಧಾರದ ಮೇಲೆ ಬೆಳೆ ಮಾರಾಟದ ನಿರ್ಧಾರ ತೆಗೆದುಕೊಳ್ಳಬೇಡಿ."
        )

    }

    return messages[language]


# Generate multilingual weather response

def generate_weather_response(location, language, day="today"):

    result = get_weather(location)

    # Handle unavailable weather information

    if result is None:

        messages = {

            "en-IN":
                f"Weather information for {location} is currently unavailable. Please try again later.",

            "hi-IN":
                f"{location} के मौसम की जानकारी अभी उपलब्ध नहीं है। कृपया बाद में कोशिश करें।",

            "kn-IN":
                f"{location} ನ ಹವಾಮಾನ ಮಾಹಿತಿ ಸದ್ಯ ಲಭ್ಯವಿಲ್ಲ. ದಯವಿಟ್ಟು ನಂತರ ಪ್ರಯತ್ನಿಸಿ."

        }

        return messages[language]

    # Generate tomorrow's weather forecast

    if day == "tomorrow":

        tomorrow = result["tomorrow"]

        max_temperature = tomorrow["max_temperature"]
        min_temperature = tomorrow["min_temperature"]
        rain_probability = tomorrow["rain_probability"]

        values = [
            max_temperature,
            min_temperature,
            rain_probability
        ]

        if any(value is None for value in values):

            messages = {
                "en-IN": "Tomorrow's weather forecast is currently unavailable.",
                "hi-IN": "कल के मौसम की जानकारी अभी उपलब्ध नहीं है।",
                "kn-IN": "ನಾಳೆಯ ಹವಾಮಾನ ಮುನ್ಸೂಚನೆ ಸದ್ಯ ಲಭ್ಯವಿಲ್ಲ."
            }

            return messages[language]

        messages = {

            "en-IN": (
                f"Tomorrow's weather forecast for {location}. "
                f"The maximum temperature is expected to be "
                f"{max_temperature} degrees Celsius and the "
                f"minimum temperature {min_temperature} degrees Celsius. "
                f"The maximum probability of precipitation is "
                f"{rain_probability} percent. "
                f"Source: Open-Meteo weather forecast."
            ),

            "hi-IN": (
                f"{location} में कल के मौसम का पूर्वानुमान। "
                f"अधिकतम तापमान {max_temperature} डिग्री सेल्सियस "
                f"और न्यूनतम तापमान {min_temperature} डिग्री "
                f"सेल्सियस रहने का अनुमान है। "
                f"बारिश की अधिकतम संभावना {rain_probability} प्रतिशत है। "
                f"स्रोत: ओपन मेटियो मौसम पूर्वानुमान।"
            ),

            "kn-IN": (
                f"{location} ನಲ್ಲಿ ನಾಳೆಯ ಹವಾಮಾನ ಮುನ್ಸೂಚನೆ. "
                f"ಗರಿಷ್ಠ ತಾಪಮಾನ {max_temperature} ಡಿಗ್ರಿ ಸೆಲ್ಸಿಯಸ್ "
                f"ಮತ್ತು ಕನಿಷ್ಠ ತಾಪಮಾನ {min_temperature} ಡಿಗ್ರಿ "
                f"ಸೆಲ್ಸಿಯಸ್ ಎಂದು ಅಂದಾಜಿಸಲಾಗಿದೆ. "
                f"ಮಳೆಯ ಗರಿಷ್ಠ ಸಾಧ್ಯತೆ {rain_probability} ಪ್ರತಿಶತವಾಗಿದೆ. "
                f"ಮೂಲ: ಓಪನ್ ಮೆಟಿಯೋ ಹವಾಮಾನ ಮುನ್ಸೂಚನೆ."
            )

        }

        return messages[language]

    
    # Extract weather information

    current = result["current"]

    today = result["today"]

    temperature = current["temperature"]

    humidity = current["humidity"]

    wind_speed = current["wind_speed"]

    weather_code = current["weather_code"]

    max_temperature = today["max_temperature"]

    min_temperature = today["min_temperature"]

    rain_probability = today["rain_probability"]

    # Convert weather code into selected language

    condition = get_weather_description(
        weather_code,
        language
    )

    # Handle missing weather values

    values = [
        temperature,
        humidity,
        wind_speed,
        max_temperature,
        min_temperature,
        rain_probability
    ]

    if any(value is None for value in values):

        messages = {
            "en-IN": "Complete weather information is currently unavailable.",
            "hi-IN": "मौसम की पूरी जानकारी अभी उपलब्ध नहीं है।",
            "kn-IN": "ಸಂಪೂರ್ಣ ಹವಾಮಾನ ಮಾಹಿತಿ ಸದ್ಯ ಲಭ್ಯವಿಲ್ಲ."
        }

        return messages[language]

    # Generate multilingual response

    messages = {

        "en-IN": (
            f"The current temperature in {location} "
            f"is {temperature} degrees Celsius. "
            f"Weather condition: {condition}. "
            f"Humidity is {humidity} percent. "
            f"Wind speed is {wind_speed} kilometers per hour. "
            f"Today's maximum temperature is expected to be "
            f"{max_temperature} degrees and minimum temperature "
            f"{min_temperature} degrees Celsius. "
            f"Today's maximum probability of precipitation is "
            f"{rain_probability} percent. "
            f"Source: Open-Meteo weather forecast."
        ),

        "hi-IN": (
            f"{location} में वर्तमान तापमान "
            f"{temperature} डिग्री सेल्सियस है। "
            f"मौसम की स्थिति: {condition}। "
            f"हवा में नमी {humidity} प्रतिशत है। "
            f"हवा की गति {wind_speed} किलोमीटर प्रति घंटा है। "
            f"आज का अधिकतम तापमान {max_temperature} डिग्री "
            f"और न्यूनतम तापमान {min_temperature} डिग्री रहने का अनुमान है। "
            f"आज वर्षा की अधिकतम संभावना "
            f"{rain_probability} प्रतिशत है। "
            f"स्रोत: ओपन मेटियो मौसम पूर्वानुमान।"
        ),

        "kn-IN": (
            f"{location} ನಲ್ಲಿ ಪ್ರಸ್ತುತ ತಾಪಮಾನ "
            f"{temperature} ಡಿಗ್ರಿ ಸೆಲ್ಸಿಯಸ್ ಆಗಿದೆ. "
            f"ಹವಾಮಾನ ಸ್ಥಿತಿ: {condition}. "
            f"ತೇವಾಂಶ {humidity} ಪ್ರತಿಶತವಾಗಿದೆ. "
            f"ಗಾಳಿಯ ವೇಗ ಗಂಟೆಗೆ {wind_speed} ಕಿಲೋಮೀಟರ್ ಆಗಿದೆ. "
            f"ಇಂದಿನ ಗರಿಷ್ಠ ತಾಪಮಾನ {max_temperature} ಡಿಗ್ರಿ "
            f"ಮತ್ತು ಕನಿಷ್ಠ ತಾಪಮಾನ {min_temperature} ಡಿಗ್ರಿ ಎಂದು ಅಂದಾಜಿಸಲಾಗಿದೆ. "
            f"ಇಂದು ಮಳೆಯ ಗರಿಷ್ಠ ಸಾಧ್ಯತೆ "
            f"{rain_probability} ಪ್ರತಿಶತವಾಗಿದೆ. "
            f"ಮೂಲ: ಓಪನ್ ಮೆಟಿಯೋ ಹವಾಮಾನ ಮುನ್ಸೂಚನೆ."
        )

    }

    return messages[language]


# Generate response based on intent and language




# Generate multilingual crop guidance response

def generate_crop_guidance_response(
    crop, language, topic=None
):

    result = get_crop_guidance(
        crop, language, topic
    )

    crop_name = CROP_NAMES.get(
        crop, {}
    ).get(language, crop)

    if result is None:

        messages = {

            "en-IN": (
                f"Crop guidance for {crop_name} "
                f"is currently unavailable."
            ),

            "hi-IN": (
                f"{crop_name} की खेती की जानकारी "
                f"अभी उपलब्ध नहीं है।"
            ),

            "kn-IN": (
                f"{crop_name} ಬೆಳೆಯ ಮಾಹಿತಿ "
                f"ಸದ್ಯ ಲಭ್ಯವಿಲ್ಲ."
            )

        }

        return messages[language]

    disclaimers = {

        "en-IN": (
            "This is general agricultural guidance. "
            "Consult your local agricultural expert "
            "for specific recommendations."
        ),

        "hi-IN": (
            "यह सामान्य कृषि जानकारी है। "
            "विशेष सलाह के लिए स्थानीय कृषि विशेषज्ञ "
            "से संपर्क करें।"
        ),

        "kn-IN": (
            "ಇದು ಸಾಮಾನ್ಯ ಕೃಷಿ ಮಾರ್ಗದರ್ಶನವಾಗಿದೆ. "
            "ನಿರ್ದಿಷ್ಟ ಸಲಹೆಗಾಗಿ ಸ್ಥಳೀಯ ಕೃಷಿ "
            "ತಜ್ಞರನ್ನು ಸಂಪರ್ಕಿಸಿ."
        )

    }

    return result + " " + disclaimers[language]



def generate_response(
    intent,
    crop,
    language,
    location=None,
    day="today",
    topic=None
):

    if language not in RESPONSES:

        language = "en-IN"

    messages = RESPONSES[language]

    crop_name = None

    if crop:

        crop_name = CROP_NAMES.get(
            crop, {}
        ).get(language, crop)

    # Mandi price response

    if intent == "market_price":

        if not crop:

            return messages["missing_crop"]

        if not location:

            return messages["market_price"].format(
                crop=crop_name
            )

        return generate_mandi_response(
            crop, location, language
        )

    # Weather response

    elif intent == "weather":

        if not location:

            return messages["weather"]

        return generate_weather_response(
            location, language, day
        )

    # Crop guidance response

    elif intent == "crop_guidance":

        if not crop:

            return messages["missing_guidance_crop"]

        return generate_crop_guidance_response(
            crop, language, topic
        )

    # Government scheme response

    elif intent == "government_scheme":

        return messages["government_scheme"]

    # Unknown question

    else:

        return messages["unknown"]
