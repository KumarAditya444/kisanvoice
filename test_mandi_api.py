
import os
import requests
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Read API key
API_KEY = os.getenv("MANDI_API_KEY")

# Government API endpoint
API_URL = (
    "https://api.data.gov.in/resource/"
    "9ef84268-d588-465a-a308-a864a43d0070"
)

# Check API key
if not API_KEY:
    print("API key not found in .env file.")
    exit()

# API parameters
params = {
    "api-key": API_KEY,
    "format": "json",
    "limit": 1
}

try:

    response = requests.get(
        API_URL,
        params=params,
        timeout=60
    )

    print("Status Code:", response.status_code)

    if response.status_code == 200:

        data = response.json()

        print("\nAPI Response:\n")

        print(json.dumps(
            data,
            indent=4,
            ensure_ascii=False
        ))

    else:

        print("API request failed.")

except requests.exceptions.RequestException as e:

    print("Unable to connect to the government API.")

    print("Error Type:", type(e).__name__)

    print("Error Details:", str(e).replace(API_KEY, "[REDACTED]"))
