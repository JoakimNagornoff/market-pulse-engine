from typing import Any

from models.news_article import NewsArticle
from models.processing_context import ProcessingContext
from processors.base_processor import Processor


class NormalizeProcessor(Processor):

    def process(self, context: ProcessingContext) -> None:
        normalized_articles: list[NewsArticle] = []

        for article in context.articles:
            try:
                normalized_article = self._normalize(article)

                if normalized_article is not None:
                    normalized_articles.append(normalized_article)

            except Exception as error:
                context.errors.append(
                    f"NormalizeProcessor: could not normalize article: {error}"
                )

        context.articles = normalized_articles
        context.statistics["normalized_articles"] = len(normalized_articles)

    @staticmethod
    def _normalize(
        article: NewsArticle | dict[str, Any],
    ) -> NewsArticle | None:

        if isinstance(article, NewsArticle):
            return NewsArticle(
                title=(article.title or "").strip(),
                link=(article.link or "").strip(),
                source=(article.source or "").strip(),
                source_type=(article.source_type or "").strip(),
                category=(article.category or "").strip(),
                published=article.published or "",
                description=(article.description or "").strip(),
                image=(article.image or "").strip(),
            )

        if isinstance(article, dict):
            return NewsArticle(
                title=(article.get("title") or "").strip(),
                link=(article.get("link") or "").strip(),
                source=(article.get("source") or "").strip(),
                source_type=(article.get("source_type") or "").strip(),
                category=(article.get("category") or "").strip(),
                published=article.get("published") or "",
                description=(article.get("description") or "").strip(),
                image=(article.get("image") or "").strip(),
            )

        raise TypeError(
            f"Unsupported article type: {type(article).__name__}"
        )