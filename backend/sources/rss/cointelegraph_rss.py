from sources.rss.base_rss_source import BaseRSSSource


class CoinTelegraphRSS(BaseRSSSource):

    source_name = "CoinTelegraph"
    source_type = "rss"
    category = "crypto"

    feed_url = "https://cointelegraph.com/rss"