from managers.source_manager import SourceManager
from models.processing_context import ProcessingContext
from processors.pipeline import ProcessorPipeline
from services.cache_service import NewsCache


news_cache = NewsCache(
    ttl_minutes=10
)

source_manager = SourceManager()

pipeline = ProcessorPipeline()


def filter_news(
    articles,
    category=None,
    source=None,
    source_type=None,
):
    """
    Filtrerar redan hämtade och bearbetade NewsArticle-objekt.
    """

    filtered_articles = articles

    if category:
        filtered_articles = [
            article
            for article in filtered_articles
            if article.category.lower() == category.lower()
        ]

    if source:
        filtered_articles = [
            article
            for article in filtered_articles
            if article.source.lower() == source.lower()
        ]

    if source_type:
        filtered_articles = [
            article
            for article in filtered_articles
            if article.source_type.lower() == source_type.lower()
        ]

    return filtered_articles


def get_all_news(
    category=None,
    source=None,
    source_type=None,
):
    """
    Hämtar nyheter från cache eller externa sources.

    Om cachen är tom:
    1. Hämta artiklar från alla registrerade sources.
    2. Skapa ett ProcessingContext.
    3. Kör artiklarna genom processor-pipelinen.
    4. Spara de färdigbearbetade artiklarna i cache.
    5. Filtrera och serialisera artiklarna.
    """

    cached_news = news_cache.get()

    if cached_news is None:
        raw_articles, source_errors = source_manager.fetch_all()

        context = ProcessingContext(
            articles=raw_articles,
            metadata={
                "cache_hit": False,
            },
            statistics={
                "raw_articles": len(raw_articles),
                "sources": len(source_manager.get_sources()),
                "source_errors": len(source_errors),
            },
            errors=source_errors,
        )

        pipeline.process(context)

        context.statistics["processed_articles"] = len(
            context.articles
        )

        cached_news = context.articles

        news_cache.set(cached_news)

        print("Pipeline statistics:", context.statistics)

        if context.errors:
            print("Source errors:", context.errors)

    filtered_articles = filter_news(
        articles=cached_news,
        category=category,
        source=source,
        source_type=source_type,
    )

    return [
        article.to_dict()
        for article in filtered_articles
    ]


def refresh_news():
    """
    Rensar cache och hämtar nya artiklar.
    """

    news_cache.clear()

    return get_all_news()
