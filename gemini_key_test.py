import os
import httpx

from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / ".env"

load_dotenv(dotenv_path=env_path, override=True)

api_key = os.getenv("GEMINI_API_KEY", "").strip()

print("Environment file found:", env_path.exists())
print("API key loaded:", bool(api_key))

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")

url = "https://generativelanguage.googleapis.com/v1beta/models"

headers = {
    "x-goog-api-key": api_key
}

response = httpx.get(
    url,
    headers=headers,
    timeout=30
)

print("HTTP Status:", response.status_code)

if response.status_code == 200:

    print("SUCCESS: Gemini API key is valid")
    print("\nAvailable Models:\n")

    for model in response.json().get("models", []):
        if "generateContent" in model.get(
            "supportedGenerationMethods", []
        ):
            print(model["name"])

else:
    print("Error:", response.text)