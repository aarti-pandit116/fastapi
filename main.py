from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup
import time

app = FastAPI()

#Cache storage
cache_data = []
last_fetch = 0

@app.get("/news")
def get_news(page: int = 1, limit: int = 5):
    global cache_data, last_fetch

    start = time.time()
    if start - last_fetch > 60:
        print("Fetching fresh data")
        url = "https://news.ycombinator.com"

        response = requests.get(url)
        # response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        news_items = []
        for item in soup.find_all('span', class_='titleline'):
            news_items.append(item.get_text(strip=True))

        cache_data = news_items
        last_fetch = start 
    else:
        print("Using cached data")
        news_items = cache_data
    end = time.time()
    time_taken = round(end - start,4)

#Pagination logic
    return {
        "time_taken": time_taken,
        "limit": limit,
        "length": len(news_items),
        "news": cache_data[:5]
    }
