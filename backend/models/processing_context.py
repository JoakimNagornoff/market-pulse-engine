from dataclasses import dataclass, field

from models.news_article import NewsArticle
from typing import Any


@dataclass(slots=True)
class ProcessingContext:

    articles: list[NewsArticle | dict]

    metadata: dict[str, Any] = field(default_factory=dict)

    statistics: dict[str, Any] = field(default_factory=dict)

    errors: list[str] = field(default_factory=list)