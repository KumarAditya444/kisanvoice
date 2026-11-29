
# 🌱 KisanVoice

### Speak. Understand. Grow.

KisanVoice is a multilingual, voice-first agricultural
assistant designed to make agricultural information
more accessible to Indian farmers.

It enables farmers to access mandi prices, weather
forecasts and crop guidance through natural voice
conversations in English, Hindi and Kannada.

**Hackathon Theme:** Livelihoods and Small Business

**Project Status:** Working Prototype (MVP)

---

## Quick Start Using Docker (Recommended)

KisanVoice supports one-command deployment using Docker
Compose and does not require any secret API keys or
a `.env` file to start.

### Prerequisites

- Docker Desktop or Docker Engine
- Docker Compose
- Google Chrome or another compatible browser
- Microphone access
- Internet connection for image downloads and online services

### 1. Clone the Repository

```bash
git clone https://github.com/KumarAditya444/kisanvoice.git
cd kisanvoice
```

### 2. Build and Start the Application

```bash
docker compose up --build
```

Docker automatically downloads the Python base image,
installs the required dependencies, builds the application
image and starts the Flask server.

### 3. Open the Application

Visit:

http://localhost:5000

Allow microphone access, select your preferred language
and start asking agricultural questions.

No additional API keys or environment configuration
are required for startup.

### Run in Background

```bash
docker compose up --build -d
```

### Check Container Status

```bash
docker compose ps
```

### View Application Logs

```bash
docker compose logs --tail=50
```

### Stop the Application

```bash
docker compose down
```

### Docker Configuration

| Component | Configuration |
|---|---|
| Base Image | Python 3.12 Slim |
| Application Framework | Flask |
| Container Port | 5000 |
| Host Port | 5000 |
| Server Host | 0.0.0.0 |
| Debug Mode | Disabled |
| Secret API Keys Required for Startup | No |
| Environment File Required | No |

The Docker setup is intended for demonstrating the
hackathon prototype and is not a production-ready
deployment.

---

## Problem Statement

Many Indian farmers face challenges accessing agricultural
information because of language barriers, limited digital
literacy and complex text-based interfaces.

Agricultural information is often distributed across
multiple platforms, making it difficult for farmers
to quickly find relevant information.

KisanVoice addresses these challenges through a simple
voice-first interface that reduces the need for typing
and navigating complicated applications.

## Target Users

KisanVoice is primarily designed for:

- Small and marginal farmers.
- Farmers who prefer regional languages.
- Farmers with limited digital literacy.
- Rural agricultural communities.
- Users seeking convenient access to agricultural information.

## Proposed Solution

KisanVoice provides a unified voice-first interface
through which farmers can ask agricultural questions
in their preferred language and receive spoken responses.

The application combines speech recognition, rule-based
language processing, conversational context management,
external APIs and a local agricultural knowledge base.

The objective is to make agricultural information
easier to access through natural conversations.

---

## Key Features

### 🎙️ Multilingual Voice Interaction

- Speech-to-text using the Web Speech API.
- Automatic text-to-speech responses.
- English, Hindi and Kannada language support.
- Keyword-based intent and entity detection.
- Empty speech transcript validation.
- Duplicate request prevention.
- Improved microphone state management.
- Multilingual error messages.
- API request timeout handling.

### 📊 Mandi Price Information

- Crop and location-based price enquiries.
- Minimum, maximum and modal prices.
- Price conversion from quintals to kilograms.
- Optional AGMARKNET integration through Data.gov.in.
- Clearly labelled sample-data fallback when live
  market data is unavailable.

Sample mandi prices are provided for demonstration
purposes only and must not be used for actual
selling decisions.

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
guidance entries covering six crops, five topics
and three languages.

The guidance is intended for general educational
purposes and is not a substitute for professional
agricultural advice.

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
follow-up questions without requiring the user
to repeat every detail.

---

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
| HTTP Requests | Python Requests |
| Environment Configuration | python-dotenv |
| Containerization | Docker |
| Container Orchestration | Docker Compose |
| Version Control | Git and GitHub |

KisanVoice uses deterministic, rule-based language
processing and does not depend on an external
large language model.

---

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

## Docker Deployment Architecture

```mermaid
flowchart TD
    A[GitHub Repository] --> B[Docker Compose]
    B --> C[Dockerfile]
    C --> D[Python 3.12 Base Image]
    D --> E[Install Python Dependencies]
    E --> F[Copy KisanVoice Source Code]
    F --> G[Flask Application Container]
    G --> H[Expose Port 5000]
    H --> I[Browser - localhost:5000]
```

---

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
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

### Core Modules

| File | Responsibility |
|---|---|
| app.py | Flask application and API endpoints |
| intent.py | Intent, crop, day and topic detection |
| location.py | Location detection |
| conversation.py | Conversational context management |
| response.py | Multilingual response generation |
| mandi.py | Mandi price retrieval and sample fallback |
| mandi_api.py | Optional live mandi API integration |
| weather.py | Open-Meteo weather integration |
| crop_guidance.py | Local agricultural guidance retrieval |
| script.js | Voice recognition, API requests and speech synthesis |
| style.css | User interface styling |
| index.html | Application interface |
| Dockerfile | Application container build configuration |
| docker-compose.yml | Container startup and port configuration |
| .dockerignore | Excludes secrets and unnecessary files from Docker |
| .env.example | Documents optional environment variables |

---

## Manual Installation and Setup (Without Docker)

Docker is the recommended installation method.
The following steps provide an alternative for
local development.

### Prerequisites

- Python 3.12 (tested version)
- Git
- Google Chrome or another compatible browser
- Microphone access
- Internet connection for online services

### 1. Clone the Repository

```bash
git clone https://github.com/KumarAditya444/kisanvoice.git
cd kisanvoice
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app.py
```

### 6. Open the Application

Visit:

http://127.0.0.1:5000

Allow microphone access, select your preferred
language and start asking questions.

---

## Environment Variables and API Key Configuration

KisanVoice can start and demonstrate its core
features without any secret API keys or `.env` file.

The `.env.example` file documents the supported
optional environment variables.

```env
# Optional Data.gov.in API key
MANDI_API_KEY=

# Optional Flask session secret
SECRET_KEY=
```

| Variable | Required | Purpose |
|---|---|---|
| MANDI_API_KEY | No | Optional Data.gov.in API access |
| SECRET_KEY | No | Flask session signing |

When no Flask secret key is configured, the
application generates a random session secret
during startup.

Existing conversation sessions may become invalid
after restarting the application when a generated
session secret is used.

### Optional API Configuration

For optional live mandi API integration, create
a local `.env` file using `.env.example` as a template.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux or macOS:

```bash
cp .env.example .env
```

Add your own Data.gov.in API key if available.

Never commit actual API keys or the `.env` file
to GitHub.

The `.gitignore` and `.dockerignore` configurations
help prevent confidential environment files from
being committed or included in the Docker image.

### Behavior Without API Keys

| Feature | Behavior Without API Keys |
|---|---|
| Application Startup | Fully supported |
| Main User Interface | Fully supported |
| Voice Recognition | Browser-provided speech service |
| Voice Responses | Browser-provided speech synthesis |
| Mandi Prices | Clearly labelled sample-data fallback |
| Weather Information | Open-Meteo API |
| Crop Guidance | Local JSON knowledge base |
| Conversational Context | Flask sessions |

Weather and browser speech services may still
require internet connectivity.

---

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

---

## Supported Crops

| English | Hindi | Kannada |
|---|---|---|
| Tomato | टमाटर | ಟೊಮೆಟೊ |
| Onion | प्याज | ಈರುಳ್ಳಿ |
| Potato | आलू | ಆಲೂಗಡ್ಡೆ |
| Wheat | गेहूं | ಗೋಧಿ |
| Rice | चावल / धान | ಅಕ್ಕಿ / ಭತ್ತ |
| Maize | मक्का | ಮೆಕ್ಕೆಜೋಳ |

## Supported Weather Locations

The current prototype supports the following locations:

- Bengaluru
- Mumbai
- Delhi
- Ranchi
- Patna
- Pune
- Hyderabad
- Chennai
- Mysuru
- Lucknow
- Jaipur
- Indore

The sample mandi dataset currently covers selected
crop-location combinations in Bengaluru, Ranchi,
Mumbai and Delhi.

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application interface |
| POST | /api/ask | Process farmer questions |
| POST | /api/reset | Reset conversation context |

### Example API Request

Request to `/api/ask`:

```json
{
    "question": "Which soil is suitable for tomato?",
    "language": "en-IN"
}
```

### Test the API Without Voice Recognition

Windows PowerShell:

```powershell
Invoke-RestMethod `
    -Uri "http://localhost:5000/api/ask" `
    -Method Post `
    -ContentType "application/json" `
    -Body '{"question":"What is the price of tomato in Bengaluru?","language":"en-IN"}'
```

Linux or macOS:

```bash
curl -X POST http://localhost:5000/api/ask \
    -H "Content-Type: application/json" \
    -d '{"question":"What is the price of tomato in Bengaluru?","language":"en-IN"}'
```

This allows the backend to be tested independently
of browser speech recognition.

### HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Request processed successfully |
| 400 | Invalid request or empty question |

---

## Testing and Validation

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
- Docker image build.
- Docker container startup.
- Application startup without a `.env` file.
- Browser access through the exposed Docker port.
- Direct backend API requests.
- Consecutive voice interaction requests.

### Docker Validation Results

| Test | Result |
|---|---|
| Docker Compose configuration validation | Passed |
| Docker image build | Passed |
| Container startup | Passed |
| Port 5000 accessibility | Passed |
| Main screen loading | Passed |
| Startup without secret API keys | Passed |
| Startup without .env file | Passed |
| Direct backend API test | Passed |
| Sample mandi data fallback | Passed |
| Consecutive API requests | 10/10 returned HTTP 200 |
| Flask debug mode disabled in Docker | Passed |

The consecutive API request result represents
a limited development test and is not a production
reliability or accuracy benchmark.

### Voice Interaction Reliability Improvements

The frontend includes:

- Empty transcript validation.
- Duplicate speech result prevention.
- Overlapping API request prevention.
- Microphone state management.
- A 20-second API request timeout.
- Separate handling of HTTP and connection errors.
- Multilingual retry messages.

These improvements prevent empty speech transcripts
from being submitted to the backend and improve
the handling of consecutive voice interactions.

Browser speech recognition may still occasionally
fail depending on the browser, microphone and
speech service availability.

---

## Hackathon Build Requirements

| Requirement | Implementation |
|---|---|
| Public GitHub repository | Source code hosted on GitHub |
| Working prototype | KisanVoice web application |
| Docker Compose setup | docker-compose.yml |
| Docker build configuration | Dockerfile |
| Exposed application port | 5000:5000 |
| One-command startup | docker compose up --build |
| Startup without secret API keys | Supported and tested |
| Startup without .env file | Supported and tested |
| Environment variable documentation | .env.example |
| Minimum approximately 300 lines of code | 1,884 non-empty source lines counted locally |

The line count covers Python, JavaScript, HTML and CSS
files, including comments and test scripts.

---

## Current Limitations

- Live mandi API connectivity has not been
  successfully verified.
- Sample mandi prices are illustrative and must
  not be used for actual selling decisions.
- Speech recognition depends on browser support,
  microphone permissions and available language services.
- Browser speech services may require internet
  connectivity and external service availability.
- Intent detection is rule-based and may not
  understand all natural language variations.
- Crop guidance is general educational information
  and has not been independently verified by
  agricultural experts.
- Weather coverage is limited to supported locations.
- Weather forecasts depend on external API availability.
- Government schemes are planned but not implemented.
- The application has not yet undergone farmer
  field trials or production-scale testing.
- The Flask development server is intended for
  local demonstration, not production deployment.

---

## Proposed Launch Plan

### Phase 1 — Working Prototype

- Build the core multilingual voice interface.
- Implement mandi prices, weather and crop guidance.
- Implement conversational context management.
- Configure Docker-based deployment.
- Validate application startup without secret keys.

### Phase 2 — Pilot Testing

- Conduct small-scale testing with farmers.
- Collect feedback on voice recognition and usability.
- Improve regional language and dialect support.
- Validate agricultural guidance with domain experts.
- Improve live mandi data reliability.

### Phase 3 — Product Expansion

- Introduce additional regional languages.
- Integrate government scheme information.
- Expand village-level location support.
- Introduce low-bandwidth accessibility.
- Develop production-ready infrastructure.
- Explore partnerships with agricultural organizations
  and farmer communities.

The pilot testing and product expansion phases
represent proposed future work.

---

## Future Enhancements

- Reliable live mandi price integration.
- Government scheme information.
- Additional regional languages.
- Village-level location support.
- Text input accessibility.
- Low-bandwidth and offline capabilities.
- Personalized agricultural recommendations.
- Expert-verified agricultural knowledge base.
- Improved conversational language understanding.
- Farmer feedback and usability testing.
- Production deployment.

---

## Data Sources and Dependencies

| Source | Purpose |
|---|---|
| Open-Meteo | Weather forecasts |
| Data.gov.in | Optional live mandi data |
| AGMARKNET | Agricultural market information |
| Web Speech API | Browser speech recognition |
| Speech Synthesis API | Spoken responses |
| Local JSON Knowledge Base | General crop guidance |
| Local Sample Dataset | Illustrative mandi prices |

### External Resources

- Open-Meteo: https://open-meteo.com/
- Data.gov.in: https://data.gov.in/
- AGMARKNET: https://agmarknet.gov.in/
- Flask: https://flask.palletsprojects.com/
- Docker: https://www.docker.com/
- Web Speech API: https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API

---

## Privacy and Security

- No secret API keys are required for application startup.
- Confidential environment files are excluded from Git
  and Docker builds.
- Voice recognition is handled through browser-provided
  speech services, which may process audio externally.
- The application does not implement its own audio
  recording storage system.
- Conversational context is maintained through Flask sessions.
- The Docker deployment runs with Flask debug mode disabled.

This prototype has not undergone a formal security
or privacy audit.

---

## Troubleshooting

### Docker Engine Is Not Running

Open Docker Desktop and wait until the engine starts.

Verify using:

```bash
docker info
```

### Application Is Not Accessible

Check whether the container is running:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs --tail=50
```

If port 5000 is already occupied, stop the other
application using that port before starting KisanVoice.

### Changes Are Not Visible

Rebuild the Docker image after modifying source files:

```bash
docker compose up --build -d
```

Refresh the browser using Ctrl + F5.

### Microphone Is Not Working

- Use Google Chrome or another compatible browser.
- Allow microphone access.
- Verify the selected microphone.
- Select the correct recognition language.
- Check internet connectivity.
- Wait until the previous spoken response finishes.
- Speak clearly and try again.

### Live Mandi Data Is Unavailable

The application automatically uses clearly labelled
illustrative sample mandi data when available.

### Weather Information Is Unavailable

Check internet connectivity and external weather API
availability, then try again.

---

## License

This project is licensed under the MIT License.
See the LICENSE file for details.

---

## GitHub Repository

https://github.com/KumarAditya444/kisanvoice

---

Built to make agricultural information more accessible
through the power of voice.

🌱 KisanVoice — Speak. Understand. Grow.
