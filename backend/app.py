from flask import Flask
from flask_cors import CORS

from routes.news_routes import news_routes


app = Flask(__name__)

CORS(app)

app.register_blueprint(news_routes)


if __name__ == "__main__":
    app.run(debug=True)