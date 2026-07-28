from models.news_article import NewsArticle
from models.processing_context import ProcessingContext
from processors.base_processor import Processor


class NormalizeProcessor(Processor):

    def process(self, context: ProcessingContext) -> None:

        normalized = []

        for article in context.articles:

            normalized.append(
                NewsArticle(
                    title=article.get("title") or "",
                    link=article.get("link"),
                    source=article.get("source") or "Unknown",
                    source_type=article.get("source_type") or "unknown",
                    category=article.get("category") or "General",
                    published=article.get("published"),
                    description=article.get("description"),
                    image=article.get("image"),
                )
            )

        context.articles = normalized
        context.statistics["normalized_articles"] = len(normalized)