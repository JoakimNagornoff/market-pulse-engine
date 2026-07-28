from abc import ABC
from typing import Any

import feedparser

from models.news_article import NewsArticle
from sources.base_source import NewsSource


class BaseRSSSource(NewsSource, ABC):
    """
    Shared implementation for RSS-based news sources.

    Subclasses provide source metadata and a feed URL. Individual sources
    may override transformation hooks when their feed has special behavior.
    """

    source_name: str
    source_type = "rss"
    category: str
    feed_url: str

    def fetch(self) -> list[NewsArticle]:
        feed = feedparser.parse(self.feed_url)

        if getattr(feed, "bozo", False) and not feed.entries:
            error = getattr(
                feed,
                "bozo_exception",
                "Unknown RSS parsing error",
            )

            raise RuntimeError(
                f"{self.source_name}: failed to parse RSS feed: {error}"
            )

        articles: list[NewsArticle] = []

        for entry in feed.entries:
            article = self.parse_entry(entry)

            if article is not None:
                articles.append(article)

        return articles

    def parse_entry(self, entry: Any) -> NewsArticle | None:
        """
        Convert one RSS entry into a NewsArticle.

        Sources with unusual feed structures may override this entire method,
        but most sources should only need the transformation hooks below.
        """
        title = self.transform_title(entry.get("title", ""))
        link = self.transform_link(entry.get("link", ""))

        if not title or not link:
            return None

        return NewsArticle(
            title=title,
            link=link,
            source=self.source_name,
            source_type=self.source_type,
            category=self.category,
            published=self.extract_published(entry),
            description=self.transform_description(
                entry.get("summary", "")
            ),
            image=self.extract_image(entry),
        )

    def transform_title(self, title: str) -> str:
        return title.strip()

    def transform_link(self, link: str) -> str:
        return link.strip()

    def transform_description(self, description: str) -> str:
        return description.strip()

    def extract_published(self, entry: Any) -> str:
        return (
            entry.get("published")
            or entry.get("updated")
            or ""
        )

    def extract_image(self, entry: Any) -> str:
        media_content = entry.get("media_content", [])

        if media_content:
            image_url = media_content[0].get("url", "")

            if image_url:
                return image_url

        media_thumbnail = entry.get("media_thumbnail", [])

        if media_thumbnail:
            image_url = media_thumbnail[0].get("url", "")

            if image_url:
                return image_url

        enclosures = entry.get("enclosures", [])

        for enclosure in enclosures:
            enclosure_type = enclosure.get("type", "")

            if enclosure_type.startswith("image/"):
                return enclosure.get("href", "")

        return ""