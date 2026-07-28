from managers.source_manager import SourceManager
from models.processing_context import ProcessingContext
from processors.pipeline import ProcessorPipeline
from services.cache_service import NewsCache
from services.statistics_service import build_statistics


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


def paginate_news(
    articles,
    limit=50,
    offset=0,
):

    limit = max(1, min(limit, 100))
    offset = max(0, offset)

    paginated_articles = articles[
        offset:offset + limit
    ]

    return paginated_articles, limit, offset


def get_all_news(
    category=None,
    source=None,
    source_type=None,
    limit=50,
    offset=0,
):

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

    total_articles = len(filtered_articles)

    statistics = build_statistics(filtered_articles)

    paginated_articles, limit, offset = paginate_news(
        articles=filtered_articles,
        limit=limit,
        offset=offset,
    )


    return {
        "data": [
            article.to_dict()
            for article in paginated_articles
        ],
        "pagination": {
            "total": total_articles,
            "limit": limit,
            "offset": offset,
            "returned": len(paginated_articles),
        },
        "statistics": statistics,
        }

def get_news_statistics_data():
    cached_news = news_cache.get()

    if cached_news is None:
        get_all_news()
        cached_news = news_cache.get()

    return build_statistics(cached_news)

def refresh_news():
    """
    Rensar cache och hämtar nya artiklar.
    """

    news_cache.clear()

    return get_all_news()

