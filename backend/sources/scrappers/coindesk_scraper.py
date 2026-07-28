from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from sources.base_source import NewsSource


class CoinDeskScraper(NewsSource):
    source_name = "CoinDesk"
    source_type = "scraper"
    category = "Crypto"

    BASE_URL = "https://www.coindesk.com"

    def fetch(self):
        response = requests.get(
            self.BASE_URL,
            timeout=10,
            headers={
                "User-Agent": (
                    "Mozilla/5.0 "
                    "(Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 "
                    "(KHTML, like Gecko) "
                    "Chrome/131.0 Safari/537.36"
                )
            },
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        articles = []
        seen_links = set()

        for link_element in soup.select("a[href]"):
            href = link_element.get("href")

            if not href:
                continue

            link = urljoin(self.BASE_URL, href)

            if "/markets/" not in link:
                continue

            if link in seen_links:
                continue

            title = link_element.get_text(" ", strip=True)

            if not title:
                continue

            seen_links.add(link)

            articles.append({
                "title": title,
                "link": link,
                "source": self.source_name,
                "source_type": self.source_type,
                "category": self.category,
                "published": None,
                "description": None,
                "image": None,
            })

        return articles