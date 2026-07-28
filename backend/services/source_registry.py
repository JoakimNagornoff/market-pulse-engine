from sources.rss.coindesk_rss import CoinDeskRSS
from sources.rss.reuters_rss import ReutersRSS
from sources.scrappers.coindesk_scraper import CoinDeskScraper
from sources.rss.cointelegraph_rss import CoinTelegraphRSS
from sources.rss.decrypt_rss import DecryptRSS
from sources.rss.sec_rss import SECRSS
from sources.rss.federal_reserve_rss import FederalReserveRSS
from sources.rss.ecb_rss import ECBRSS
from sources.rss.bitcoin_magazine_rss import BitcoinMagazineRSS


class SourceRegistry:

    def __init__(self):

        self.sources = [
            CoinDeskRSS(),
            CoinDeskScraper(),
            ReutersRSS(),
            CoinTelegraphRSS(),
            DecryptRSS(),
            SECRSS(),
            FederalReserveRSS(),
            ECBRSS(),
            BitcoinMagazineRSS(),
        ]

    def get_sources(self):

        return self.sources