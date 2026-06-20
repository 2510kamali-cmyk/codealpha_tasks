import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("RAPIDAPI_KEY")
HOST = os.getenv("RAPIDAPI_HOST")


def translate_text(text, source, target):

    url = "https://deep-translate1.p.rapidapi.com/language/translate/v2"

    payload = {
        "q": text,
        "source": source,
        "target": target
    }

    headers = {
        "Content-Type": "application/json",
        "x-rapidapi-key": API_KEY,
        "x-rapidapi-host": HOST
    }

    response = requests.post(
        url,
        json=payload,
        headers=headers
    )

    response.raise_for_status()

    result = response.json()

    return result["data"]["translations"]["translatedText"]