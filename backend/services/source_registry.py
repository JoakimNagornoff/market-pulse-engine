from sources.rss.coindesk_rss import CoinDeskRSS
from sources.rss.reuters_rss import ReutersRSS
from sources.scrappers.coindesk_scraper import CoinDeskScraper


class SourceRegistry:

    def __init__(self):

        self.sources = [
            CoinDeskRSS(),
            CoinDeskScraper(),
             ReutersRSS(),
        ]

    def get_sources(self):

        return self.sources