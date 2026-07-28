from sources.rss.base_rss_source import BaseRSSSource


class BitcoinMagazineRSS(BaseRSSSource):
    source_name = "Bitcoin Magazine"
    source_type = "rss"
    category = "crypto"

    feed_url = "https://bitcoinmagazine.com/news/feed"