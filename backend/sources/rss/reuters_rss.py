from urllib.parse import parse_qs, unquote, urlparse

import feedparser

from models.news_article import NewsArticle
from sources.base_source import NewsSource


class ReutersRSS(NewsSource):
    """
    Fetches Reuters articles through a Google News RSS search.

    This is not an official Reuters RSS feed. Google News acts as the
    RSS provider while article ownership and attribution remain Reuters.
    """

    source_name = "Reuters"
    source_type = "rss_aggregator"
    category = "markets"

    feed_url = (
        "https://news.google.com/rss/search"
        "?q=site%3Areuters.com%20markets%20OR%20economy%20OR%20crypto"
        "&hl=en-US"
        "&gl=US"
        "&ceid=US%3Aen"
    )

    def fetch(self) -> list[NewsArticle]:
        feed = feedparser.parse(self.feed_url)

        if getattr(feed, "bozo", False) and not feed.entries:
            raise RuntimeError(
                f"Could not parse Reuters RSS adapter: "
                f"{getattr(feed, 'bozo_exception', 'unknown error')}"
            )

        articles: list[NewsArticle] = []

        for entry in feed.entries:
            title = self._clean_title(entry.get("title", ""))
            link = self._extract_article_link(entry.get("link", ""))

            if not title or not link:
                continue

            articles.append(
                NewsArticle(
                    title=title,
                    link=link,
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
    def _clean_title(title: str) -> str:
        suffixes = (
            " - Reuters",
            " — Reuters",
        )

        cleaned_title = title.strip()

        for suffix in suffixes:
            if cleaned_title.endswith(suffix):
                return cleaned_title[: -len(suffix)].strip()

        return cleaned_title

    @staticmethod
    def _extract_article_link(link: str) -> str:
        """
        Google News may return a Google redirect URL.

        When a direct URL is included as a query parameter, extract it.
        Otherwise, retain the Google News URL rather than guessing.
        """
        if not link:
            return ""

        parsed_url = urlparse(link)
        query_parameters = parse_qs(parsed_url.query)

        for parameter in ("url", "q"):
            values = query_parameters.get(parameter)

            if values:
                candidate = unquote(values[0])

                if candidate.startswith("https://www.reuters.com/"):
                    return candidate

        return link

    @staticmethod
    def _extract_image(entry) -> str:
        media_content = entry.get("media_content", [])

        if media_content:
            return media_content[0].get("url", "")

        media_thumbnail = entry.get("media_thumbnail", [])

        if media_thumbnail:
            return media_thumbnail[0].get("url", "")

        return ""