import feedparser

from models.news_article import NewsArticle
from sources.base_source import NewsSource

class CoinTelegraphRSS(NewsSource):

    source_name = "CoinTelegraph"
    source_type = "rss"
    category = "crypto"

    feed_url = "https://cointelegraph.com/rss"

    def fetch(self):

        feed = feedparser.parse(self.feed_url)

        articles = []

        for entry in feed.entries:

            articles.append(
                NewsArticle(
                    title=entry.get("title", ""),
                    link=entry.get("link", ""),
                    source=self.source_name,
                    source_type=self.source_type,
                    category=self.category,
                    published=entry.get("published", ""),
                    description=entry.get("summary", ""),
                    image=self._extract_image(entry),
                )
            )

        return articles

    @staticmethod
    def _extract_image(entry):

        media = entry.get("media_content", [])

        if media:
            return media[0].get("url", "")

        return ""