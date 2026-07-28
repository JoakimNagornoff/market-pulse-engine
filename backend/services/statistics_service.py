from collections import Counter


def build_statistics(articles):

    source_counts = Counter()
    category_counts = Counter()
    source_type_counts = Counter()

    for article in articles:
        source_counts[article.source] += 1
        category_counts[article.category] += 1
        source_type_counts[article.source_type] += 1

    return {
        "total_articles": len(articles),
        "total_sources": len(source_counts),
        "sources": dict(sorted(source_counts.items())),
        "categories": dict(sorted(category_counts.items())),
        "source_types": dict(sorted(source_type_counts.items())),
    }