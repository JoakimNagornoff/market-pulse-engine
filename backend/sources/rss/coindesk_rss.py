from typing import Any

import feedparser

from sources.rss.base_rss_source import BaseRSSSource


class CoinDeskRSS(BaseRSSSource):
    source_name = "CoinDesk"
    source_type = "rss"
    category = "Crypto"

    feed_url = "https://www.coindesk.com/arc/outboundfeeds/rss/"

    def extract_image(self, entry: Any) -> str:
        image = super().extract_image(entry)

        if image:
            return image

        return entry.get("image", {}).get("href", "")