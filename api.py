import requests
from dotenv import load_dotenv
import os

load_dotenv()

def sentiment_analysis(text):
    response = requests.get(
        f"https://api.api-ninjas.com/v1/sentiment?text={text}",
        headers={'X-Api-Key': os.environ["API_KEY"]},
        timeout=30,
    )

    return response.json()