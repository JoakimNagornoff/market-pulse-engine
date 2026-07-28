import feedparser

from sources.base_source import NewsSource


class CoinDeskRSS(NewsSource):
    source_name = "CoinDesk"
    source_type = "rss"
    category = "Crypto"

    FEED_URL = "https://www.coindesk.com/arc/outboundfeeds/rss/"

    def fetch(self):
        feed = feedparser.parse(self.FEED_URL)
        articles = []

        for entry in feed.entries[:10]:
            articles.append({
                "title": entry.get("title"),
                "link": entry.get("link"),
                "source": self.source_name,
                "source_type": self.source_type,
                "category": self.category,
                "published": entry.get("published"),
                "description": entry.get("summary"),
                "image": self._get_image(entry),
            })

        return articles

    @staticmethod
    def _get_image(entry):
        media_content = entry.get("media_content")

        if media_content:
            return media_content[0].get("url")

        media_thumbnail = entry.get("media_thumbnail")

        if media_thumbnail:
            return media_thumbnail[0].get("url")

        return None