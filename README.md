
# 🌱 KisanVoice

### Speak. Understand. Grow.

KisanVoice is a multilingual, voice-first agricultural
assistant designed to make agricultural information
more accessible to Indian farmers.

It enables farmers to access mandi prices, weather
forecasts and crop guidance through natural voice
conversations in English, Hindi and Kannada.

## Problem Statement

Many Indian farmers face challenges accessing agricultural
information because of language barriers, limited digital
literacy and complex text-based interfaces.

KisanVoice addresses these challenges through a simple
voice-first interface that reduces the need for typing
and navigating complicated applications.

## Key Features

### 🎙️ Multilingual Voice Interaction

- Speech-to-text using the Web Speech API.
- Automatic text-to-speech responses.
- English, Hindi and Kannada language support.
- Keyword-based intent and entity detection.

### 📊 Mandi Price Information

- Crop and location-based price enquiries.
- Minimum, maximum and modal prices.
- Price conversion from quintals to kilograms.
- Optional AGMARKNET integration through Data.gov.in.
- Clearly labelled sample-data fallback when live
  market data is unavailable.

### 🌦️ Weather Information

- Current temperature and weather conditions.
- Humidity and wind speed.
- Precipitation probability.
- Today's and tomorrow's weather forecasts.
- Open-Meteo API integration without an API key.

### 🌾 Crop Guidance

Supports six crops:

- Tomato
- Onion
- Potato
- Wheat
- Rice
- Maize

Provides guidance on five agricultural topics:

- Soil
- Temperature
- Irrigation
- Fertilizer
- Disease prevention

The local knowledge base contains 90 multilingual
guidance entries.

### 🧠 Conversational Context

KisanVoice remembers relevant information during
a conversation, including:

- Intent
- Crop
- Location
- Forecast day
- Crop guidance topic

Example:

User: Which soil is suitable for tomato?

User: What about irrigation?

User: What about potato?

The assistant retains relevant context to answer
follow-up questions.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Speech Recognition | Web Speech API |
| Voice Responses | Speech Synthesis API |
| Language Processing | Rule-based keyword matching |
| Conversation Memory | Flask Sessions |
| Weather API | Open-Meteo |
| Mandi API | Data.gov.in / AGMARKNET |
| Knowledge Base | JSON |
| Version Control | Git and GitHub |

## System Architecture

```mermaid
flowchart TD
    A[Farmer Voice Input] --> B[Web Speech API]
    B --> C[JavaScript Frontend]
    C --> D[Flask REST API]
    D --> E[Conversation Engine]
    E --> F[Intent and Entity Detection]
    F --> G[Response Generator]
    G --> H[Mandi Price Service]
    G --> I[Weather Service]
    G --> J[Crop Guidance Service]
    H --> K[Data.gov.in API]
    H --> L[Sample Mandi Dataset]
    I --> M[Open-Meteo API]
    J --> N[Local JSON Knowledge Base]
    K --> O[Multilingual Response]
    L --> O
    M --> O
    N --> O
    O --> P[Text-to-Speech]
    P --> Q[Farmer]
```

## Project Structure

```text
kisanvoice/
├── data/
│   ├── crop_guidance.json
│   └── mandi_prices.json
├── static/
│   ├── script.js
│   └── style.css
├── templates/
│   └── index.html
├── app.py
├── conversation.py
├── crop_guidance.py
├── intent.py
├── location.py
├── mandi.py
├── mandi_api.py
├── response.py
├── weather.py
├── test_mandi_api.py
├── test_weather_api.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10 or above
- Git
- Google Chrome or another compatible browser
- Microphone access
- Internet connection for online services

### 1. Clone the repository

```bash
git clone https://github.com/KumarAditya444/kisanvoice.git
cd kisanvoice
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

### 6. Open the application

Visit:

http://127.0.0.1:5000

Allow microphone access, select your preferred
language and start asking questions.

## API Key Configuration

KisanVoice can start and demonstrate its core
features without any secret API keys.

An optional Data.gov.in API key can be configured
by creating a local `.env` file:

```env
MANDI_API_KEY=your_api_key_here
```

Never commit the `.env` file to GitHub.

When the mandi API is unavailable or no API key
is configured, KisanVoice uses clearly labelled
illustrative sample data.

Weather and browser speech services may still
require internet connectivity.

## Example Voice Questions

### English

- What is the price of tomato in Bengaluru?
- What about onion?
- What is the weather in Ranchi?
- And tomorrow?
- Which soil is suitable for tomato?
- What about irrigation?

### Hindi

- बेंगलुरु में टमाटर का भाव क्या है?
- रांची में मौसम कैसा है?
- गेहूं के लिए कौन सी खाद अच्छी है?

### Kannada

- ಬೆಂಗಳೂರಿನಲ್ಲಿ ಟೊಮೆಟೊ ಬೆಲೆ ಎಷ್ಟು?
- ಬೆಂಗಳೂರಿನ ಹವಾಮಾನ ಹೇಗಿದೆ?
- ಭತ್ತಕ್ಕೆ ಎಷ್ಟು ನೀರು ಬೇಕು?

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application interface |
| POST | /api/ask | Process farmer questions |
| POST | /api/reset | Reset conversation context |

Example request to `/api/ask`:

```json
{
    "question": "Which soil is suitable for tomato?",
    "language": "en-IN"
}
```

## Testing

The following scenarios have been manually tested:

- Multilingual voice recognition.
- Multilingual speech synthesis.
- Intent and crop detection.
- Location detection.
- Multi-turn conversation context.
- Mandi price fallback.
- Current and tomorrow's weather forecasts.
- Crop guidance retrieval.
- Unsupported data handling.
- Weather API failure handling.
- Application operation without secret API keys.

## Current Limitations

- Live mandi API connectivity has not been
  successfully verified.
- Sample mandi prices are illustrative and must
  not be used for actual selling decisions.
- Speech recognition depends on browser support,
  microphone permissions and available language services.
- Intent detection is rule-based and may not
  understand all natural language variations.
- Crop guidance is general educational information
  and has not been independently verified by
  agricultural experts.
- Weather coverage is limited to supported locations.
- Government schemes are planned but not implemented.
- The Flask development server is intended for
  local demonstration, not production deployment.

## Future Enhancements

- Reliable live mandi price integration.
- Government scheme information.
- Additional regional languages.
- Village-level location support.
- Text input accessibility.
- Low-bandwidth and offline capabilities.
- Personalized agricultural recommendations.
- Expert-verified agricultural knowledge base.
- Production deployment.

## Data Sources and Dependencies

- Open-Meteo: https://open-meteo.com/
- Data.gov.in: https://data.gov.in/
- AGMARKNET: https://agmarknet.gov.in/
- Web Speech API: Browser-provided speech services.
- Crop guidance: Local illustrative knowledge base.

## License

This project is licensed under the MIT License.
See the LICENSE file for details.

---

Built to make agricultural information more accessible
through the power of voice.

🌱 KisanVoice — Speak. Understand. Grow.
