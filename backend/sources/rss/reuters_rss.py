from urllib.parse import parse_qs, unquote, urlparse

from sources.rss.base_rss_source import BaseRSSSource


class ReutersRSS(BaseRSSSource):
    """
    Fetches Reuters articles through a third-party RSS search adapter.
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

    def transform_title(self, title: str) -> str:
        cleaned_title = title.strip()

        suffixes = (
            " - Reuters",
            " — Reuters",
        )

        for suffix in suffixes:
            if cleaned_title.endswith(suffix):
                return cleaned_title[: -len(suffix)].strip()

        return cleaned_title

    def transform_link(self, link: str) -> str:
        link = link.strip()

        if not link:
            return ""

        parsed_url = urlparse(link)
        query_parameters = parse_qs(parsed_url.query)

        for parameter in ("url", "q"):
            values = query_parameters.get(parameter)

            if not values:
                continue

            candidate = unquote(values[0])

            if candidate.startswith("https://www.reuters.com/"):
                return candidate

        return link