from models.processing_context import ProcessingContext
from processors.normalize_processor import NormalizeProcessor
from processors.deduplicate_processor import DeduplicateProcessor
from processors.sort_processor import SortProcessor


class ProcessorPipeline:

    def __init__(self):

        self.processors = [
            NormalizeProcessor(),
            DeduplicateProcessor(),
            SortProcessor(),
        ]

    def process(self, context: ProcessingContext) -> ProcessingContext:

        for processor in self.processors:
            processor.process(context)

        return context