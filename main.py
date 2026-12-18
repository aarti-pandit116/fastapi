from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/news")
def get_news(page: int = 1, limit: int = 5):
    url = "https://news.ycombinator.com"

    response = requests.get(url)
    # response.raise_for_status()

    soup = BeautifulSoup(response.text, 'html.parser')

    news_items = []
    for item in soup.find_all('span', class_='titleline'):
        news_items.append(item.get_text(strip=True))

#Pagination logic
    start_index = (page - 1) * limit
    end_index = start_index + limit
    return {
        "page": page,
        "limit": limit,
        "length": len(news_items),
        "news": news_items[start_index:end_index]
    }
