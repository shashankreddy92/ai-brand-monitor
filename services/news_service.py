import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NEWS_API_KEY")


def get_news(brand):

    url = (
        f"https://newsapi.org/v2/everything?"
        f"q={brand}"
        f"&language=en"
        f"&sortBy=publishedAt"
        f"&pageSize=10"
        f"&apiKey={API_KEY}"
    )

    response = requests.get(url)

    data = response.json()

    return data.get("articles", [])