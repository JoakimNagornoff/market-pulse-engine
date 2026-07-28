from sources.rss.base_rss_source import BaseRSSSource


class ECBRSS(BaseRSSSource):
    source_name = "ECB"
    source_type = "rss"
    category = "central_bank"

    feed_url = "https://www.ecb.europa.eu/rss/press.html"