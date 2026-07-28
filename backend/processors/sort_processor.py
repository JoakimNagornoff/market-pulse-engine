from models.processing_context import ProcessingContext
from processors.base_processor import Processor


class SortProcessor(Processor):

    def process(self, context: ProcessingContext) -> None:

        context.articles.sort(
            key=lambda article: article.published or "",
            reverse=True,
        )