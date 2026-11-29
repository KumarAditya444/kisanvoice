
from intent import (
    detect_intent,
    detect_crop,
    detect_day,
    detect_topic
)

from location import detect_location


def process_conversation(question, previous_context=None):

    if previous_context is None:

        previous_context = {}

    # Detect information from the current question

    intent = detect_intent(question)
    crop = detect_crop(question)
    location = detect_location(question)
    day = detect_day(question)
    topic = detect_topic(question)

    previous_intent = previous_context.get("intent")

    # Identify crop guidance questions

    if topic is not None:

        if intent in ["unknown", "crop_guidance", "weather"]:

            if crop is not None:

                if location is None and day is None:

                    intent = "crop_guidance"

            elif previous_intent == "crop_guidance":

                if location is None and day is None:

                    intent = "crop_guidance"

    # Handle follow-up questions

    if intent == "unknown":

        intent = previous_context.get("intent", "unknown")

        if crop is None:

            crop = previous_context.get("crop")

        if location is None:

            location = previous_context.get("location")

        if day is None:

            day = previous_context.get("day")

        if topic is None:

            topic = previous_context.get("topic")

    # Handle weather conversation

    if intent == "weather":

        if previous_intent == "weather":

            if location is None:

                location = previous_context.get("location")

        if day is None:

            day = "today"

    else:

        day = None

    # Handle crop guidance conversation

    if intent == "crop_guidance":

        if previous_intent == "crop_guidance":

            if crop is None:

                crop = previous_context.get("crop")

    else:

        topic = None

    # Store updated conversation context

    context = {

        "intent": intent,

        "crop": crop,

        "location": location,

        "day": day,

        "topic": topic

    }

    return context


# Test conversation memory

if __name__ == "__main__":

    context = {}

    while True:

        question = input(
            "\nEnter your question (or type exit): "
        )

        if question.lower().strip() == "exit":

            print("Testing completed.")

            break

        context = process_conversation(
            question,
            context
        )

        print("Detected Intent:", context["intent"])

        print("Detected Crop:", context["crop"])

        print("Detected Location:", context["location"])

        print("Detected Day:", context["day"])

        print("Detected Topic:", context["topic"])
