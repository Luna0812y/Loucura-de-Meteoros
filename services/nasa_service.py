# services/nasa_service.py
import os
import requests
from dotenv import load_dotenv

load_dotenv()
NASA_API_KEY = os.getenv("NASA_API_KEY")

BASE_URL = "https://api.nasa.gov/neo/rest/v1"

def get_neo_feed(start_date: str, end_date: str):
    url = f"{BASE_URL}/feed"
    params = {
        "start_date": start_date,
        "end_date": end_date,
        "api_key": NASA_API_KEY
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()
