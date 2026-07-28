from sources.rss.coindesk_rss import CoinDeskRSS
from sources.rss.reuters_rss import ReutersRSS
from sources.scrappers.coindesk_scraper import CoinDeskScraper
from sources.rss.cointelegraph_rss import CoinTelegraphRSS
from sources.rss.decrypt_rss import DecryptRSS


class SourceRegistry:

    def __init__(self):

        self.sources = [
            CoinDeskRSS(),
            CoinDeskScraper(),
            ReutersRSS(),
            CoinTelegraphRSS(),
            DecryptRSS(),
        ]

    def get_sources(self):

        return self.sources