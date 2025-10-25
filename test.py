# main.py
from dotenv import load_dotenv
import os
import requests  # or use the Higgs SDK if available

# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("HIGGS_API_KEY")
USERNAME = os.getenv("HIGGS_USERNAME")

if not API_KEY or not USERNAME:
    raise ValueError("Missing API credentials! Check .env file.")

print(f"Authenticated as {USERNAME}")

# Example: Making a POST request (replace with Higgs API endpoint)
url = "https://api.higgs.ai/v1/example"  # change based on their docs

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}

payload = {"message": "hello, world"} ## replace this later

response = requests.post(url, json=payload, headers=headers)

print("Response:", response.json())