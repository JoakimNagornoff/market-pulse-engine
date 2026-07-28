from flask import Blueprint, jsonify, request

from services.news_service import (
    get_all_news,
    refresh_news,
    get_news_statistics_data,
)


news_routes = Blueprint(
    "news_routes",
    __name__,
)


@news_routes.route("/api/news", methods=["GET"])
def get_news():
    category = request.args.get("category")
    source = request.args.get("source")
    source_type = request.args.get("source_type")

    limit = request.args.get(
        "limit",
        default=50,
        type=int,
    )

    offset = request.args.get(
        "offset",
        default=0,
        type=int,
    )

    result = get_all_news(
        category=category,
        source=source,
        source_type=source_type,
        limit=limit,
        offset=offset,
    )

    return jsonify(result)


@news_routes.route("/api/news/refresh", methods=["POST"])
def refresh():
    result = refresh_news()

    return jsonify(result)

@news_routes.route("/api/news/statistics", methods=["GET"])
def get_news_statistics():
    statistics = get_news_statistics_data()

    return jsonify(statistics)