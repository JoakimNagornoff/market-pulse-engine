from flask import Blueprint, jsonify, request

from services.news_service import get_all_news


news_routes = Blueprint(
    "news_routes",
    __name__,
)


@news_routes.route("/api/news")
def get_news():
    category = request.args.get("category")
    source = request.args.get("source")
    source_type = request.args.get("source_type")

    articles = get_all_news(
        category=category,
        source=source,
        source_type=source_type,
    )

    return jsonify({
        "count": len(articles),
        "articles": articles,
    })