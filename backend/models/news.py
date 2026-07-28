from dataclasses import dataclass
from typing import Optional


@dataclass
class NewsArticle:
    id: str
    title: str
    link: str
    source: str
    category: str
    published: Optional[str] = None
    description: Optional[str] = None
    image: Optional[str] = None

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "link": self.link,
            "source": self.source,
            "category": self.category,
            "published": self.published,
            "description": self.description,
            "image": self.image,
        }