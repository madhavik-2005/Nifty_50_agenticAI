import feedparser

RSS = [
    "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms",
    "https://www.moneycontrol.com/rss/marketreports.xml"
]

def fetch_news():
    news = []
    for url in RSS:
        feed = feedparser.parse(url)
        for e in feed.entries[:5]:
            news.append(e.title)
    return news