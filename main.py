import requests
from bs4 import BeautifulSoup
from fastapi import FastAPI

app = FastAPI()
"""USING FASTAPI"""
@app.get("/")
def get_data():
    url = "https://indianexpress.com/" 
    response = requests.get(url) 
    soup = BeautifulSoup(response.text, 'html.parser')
    title = []
    for item in soup.find_all('a', class_='topblockNews__sidebarLink'):
        title.append(item.text.strip())
    return {"titles": title[:5]} 



"""IN PYTHON"""

# url = "https://example.com"  # Replace with the target URL
# response = requests.get(url)

# soup = BeautifulSoup(response.text, 'html.parser')
# print(soup.title.text)  # Print the formatted HTML content
 