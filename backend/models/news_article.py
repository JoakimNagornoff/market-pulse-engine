from dataclasses import asdict
from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class NewsArticle:

    title: str
    link: str
    source: str
    source_type: str
    category: str

    published: Optional[str] = None
    description: Optional[str] = None
    image: Optional[str] = None

    def to_dict(self):
        return asdict(self)