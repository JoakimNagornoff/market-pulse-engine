from models.processing_context import ProcessingContext
from processors.base_processor import Processor


class DeduplicateProcessor(Processor):

    def process(self, context: ProcessingContext) -> None:

        unique_articles = []
        seen_links = set()

        for article in context.articles:

            if not article.link:
                unique_articles.append(article)
                continue

            if article.link in seen_links:
                continue

            seen_links.add(article.link)
            unique_articles.append(article)

        removed = len(context.articles) - len(unique_articles)

        context.articles = unique_articles
        context.statistics["duplicates_removed"] = removed