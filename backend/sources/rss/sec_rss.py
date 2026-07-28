from sources.rss.base_rss_source import BaseRSSSource


class SECRSS(BaseRSSSource):
    source_name = "SEC"
    source_type = "rss"
    category = "regulation"

    feed_url = "https://www.sec.gov/news/pressreleases.rss"