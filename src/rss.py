import feedparser

RSS_URL = "https://feeds.feedburner.com/TheHackersNews"


def get_latest_news(limit=5):
    feed = feedparser.parse(RSS_URL)

    print(feed.keys())
    print(feed)
    print(feed.bozo)
    print(len(feed.entries))

    news = []

    for entry in feed.entries[:limit]:
        news.append({
            "title": entry.title,
            "link": entry.link
        })

    return news

if __name__ == "__main__":
    news = get_latest_news()

    for item in news:
        print(item["title"])