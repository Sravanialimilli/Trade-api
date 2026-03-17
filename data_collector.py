import requests
import os
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

def get_market_data(sector: str):
    url = f"https://newsapi.org/v2/everything?q={sector}&apiKey={NEWS_API_KEY}"
    
    response = requests.get(url)
    
    if response.status_code != 200:
        return ["No data available"]

    data = response.json()
    
    articles = []
    for article in data.get("articles", [])[:5]:
        articles.append(article["title"])

    return articles