from sources.rss.coindesk_rss import CoinDeskRSS
from sources.rss.reuters_rss import ReutersRSS
from sources.scrappers.coindesk_scraper import CoinDeskScraper
from sources.rss.cointelegraph_rss import CoinTelegraphRSS


class SourceRegistry:

    def __init__(self):

        self.sources = [
            CoinDeskRSS(),
            CoinDeskScraper(),
            ReutersRSS(),
            CoinTelegraphRSS(),
        ]

    def get_sources(self):

        return self.sources