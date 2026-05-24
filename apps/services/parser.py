import feedparser

def fetch_news(query="..."):

    feed = feedparser.parse(f"https://news.google.com/rss/search?q={query}")

    articles = []

    for entry in feed.entries:
        articles.append(
            {
                "title": entry.title,
                "link": entry.link,
                "source": "Google News",

            }
        )
    return articles