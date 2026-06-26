import os
import requests
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")


def get_latest_news():
    url = "https://newsapi.org/v2/everything"

    params = {
    "q": 'cybersecurity OR ransomware OR malware OR vulnerability OR CVE OR hacking',
    "searchIn": "title,description",
    "language": "en",
    "sortBy": "publishedAt",
    "pageSize": 5,
    "apiKey": NEWS_API_KEY
}

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return None

    data = response.json()

    return data["articles"]


if __name__ == "__main__":
    news = get_latest_news()

    if news is None:
        print("Ошибка при получении новостей")
    else:
        for article in news:
            print(article["title"])
