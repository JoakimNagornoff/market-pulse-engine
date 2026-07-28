from services.source_registry import SourceRegistry


class SourceManager:

    def __init__(self):

        self.registry = SourceRegistry()

    def get_sources(self):

        return self.registry.get_sources()

    def fetch_all(self):

        articles = []
        errors = []

        for source in self.registry.get_sources():

            try:
                articles.extend(source.fetch())

            except Exception as error:

                errors.append(
                    f"{source.source_name}: {error}"
                )

        return articles, errors