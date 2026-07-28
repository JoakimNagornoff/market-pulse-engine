from sources.rss.base_rss_source import BaseRSSSource


class FederalReserveRSS(BaseRSSSource):
    source_name = "Federal Reserve"
    source_type = "rss"
    category = "central_bank"

    feed_url = "https://www.federalreserve.gov/feeds/press_all.xml"