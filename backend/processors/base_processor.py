from abc import ABC, abstractmethod

from models.processing_context import ProcessingContext


class Processor(ABC):

    @abstractmethod
    def process(self, context: ProcessingContext):
        pass