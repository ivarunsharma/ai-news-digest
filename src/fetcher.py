import os
import feedparser
from newsapi import NewsApiClient
from dotenv import load_dotenv
import newspaper

load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

RSS_FEEDS = {
    "Technology": "http://feeds.bbci.co.uk/news/technology/rss.xml",
    "Business":   "http://feeds.bbci.co.uk/news/business/rss.xml",
    "Science":    "http://feeds.bbci.co.uk/news/science_and_environment/rss.xml",
    "World":      "http://feeds.bbci.co.uk/news/world/rss.xml",
}


def fetch_from_rss(topic: str, max_articles: int = 5) -> list:
    """
    Fetch headlines from BBC RSS feed for a given topic.

    Returns a list of dicts with title, url, source.
    """
    feed_url = RSS_FEEDS.get(topic)
    if not feed_url:
        return []

    feed = feedparser.parse(feed_url)
    articles = []
    for entry in feed.entries[:max_articles]:
        articles.append({
            "title":  entry.get("title", "No title"),
            "url":    entry.get("link", ""),
            "source": "BBC News",
            "topic":  topic,
        })
    return articles


def fetch_from_newsapi(topic: str, max_articles: int = 5) -> list:
    """
    Fetch headlines from NewsAPI for a given topic.

    Returns a list of dicts with title, url, source.
    """
    api_key = os.getenv("NEWS_API_KEY")
    if not api_key:
        return []

    try:
        client = NewsApiClient(api_key=api_key)
        response = client.get_top_headlines(
            q=topic.lower(),
            language="en",
            page_size=max_articles
        )
        articles = []
        for item in response.get("articles", []):
            if item.get("url") and item.get("title"):
                articles.append({
                    "title":  item["title"],
                    "url":    item["url"],
                    "source": item.get("source", {}).get("name", "Unknown"),
                    "topic":  topic,
                })
        return articles
    except Exception:
        return []


def fetch_article_text(url: str) -> str:
    """Scrape and return full article text from a URL."""
    try:
        article = newspaper.Article(url)
        article.download()
        article.parse()
        return article.text[:3000]  # cap at 3000 chars to save tokens
    except Exception:
        return ""


def fetch_all(topics: list, max_per_topic: int = 5) -> list:
    """
    Fetch articles from both RSS and NewsAPI for given topics.
    Falls back to RSS only if NewsAPI key is missing.
    """
    all_articles = []
    for topic in topics:
        rss     = fetch_from_rss(topic, max_per_topic)
        newsapi = fetch_from_newsapi(topic, max_per_topic)

        # deduplicate by URL
        seen = set()
        for a in rss + newsapi:
            if a["url"] not in seen:
                seen.add(a["url"])
                all_articles.append(a)

    return all_articles