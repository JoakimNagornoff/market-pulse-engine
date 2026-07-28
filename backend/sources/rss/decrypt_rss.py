from sources.rss.base_rss_source import BaseRSSSource


class DecryptRSS(BaseRSSSource):

    source_name = "Decrypt"
    source_type = "rss"
    category = "crypto"
    feed_url = "https://decrypt.co/feed"
