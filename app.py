
import os
import secrets

from flask import Flask, render_template, request, jsonify, session

from conversation import process_conversation
from response import generate_response


app = Flask(__name__)


# Secret key for signing session cookies

app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)


# Homepage route

@app.route("/")
def home():

    return render_template("index.html")


# REST API endpoint

@app.route("/api/ask", methods=["POST"])
def ask():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):

        return jsonify({
            "error": "Invalid request"
        }), 400

    question = data.get("question", "")
    language = data.get("language", "en-IN")

    if not isinstance(question, str) or not question.strip():

        return jsonify({
            "error": "Question cannot be empty"
        }), 400

    if language not in ["en-IN", "hi-IN", "kn-IN"]:

        language = "en-IN"

    question = question.strip()

    # Retrieve previous conversation

    previous_context = session.get("context", {})

    # Process the current question

    context = process_conversation(
        question,
        previous_context
    )

    # Save updated conversation

    session["context"] = context

    # Extract information

    intent = context["intent"]
    crop = context["crop"]
    location = context["location"]
    day = context["day"]
    topic = context["topic"]

    reply = generate_response(intent, crop, language, location, day, topic)

    return jsonify({
    "question": question,
    "language": language,
    "intent": intent,
    "crop": crop,
    "location": location,
    "day": day,
    "topic": topic,
    "response": reply
})


# Reset conversation endpoint

@app.route("/api/reset", methods=["POST"])
def reset():

    session.pop("context", None)

    return jsonify({
        "message": "Conversation reset successfully"
    })


if __name__ == "__main__":

    app.run(debug=True)
