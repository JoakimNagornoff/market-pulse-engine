from datetime import datetime, timedelta


class NewsCache:

    def __init__(self, ttl_minutes=10):
        self.articles = []
        self.updated_at = None
        self.ttl = timedelta(
            minutes=ttl_minutes
        )

    def is_valid(self):
        if not self.updated_at:
            return False

        return (
            datetime.now() - self.updated_at
            < self.ttl
        )

    def get(self):
        if not self.is_valid():
            return None

        return self.articles

    def set(self, articles):
        self.articles = articles
        self.updated_at = datetime.now()

    def clear(self):
        self.articles = []
        self.updated_at = None