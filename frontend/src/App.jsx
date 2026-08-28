import { useEffect, useState } from "react";

import Header from "./components/Header";
import FilterBar from "./components/FilterBar";
import NewsCard from "./components/NewsCard";
import ArticleModal from "./components/ArticleModal";

import "./App.css";

function App() {
  const [news, setNews] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState("All");

  const [selectedArticleIndex, setSelectedArticleIndex] = useState(null);

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchNews = async () => {
    try {
      setLoading(true);
      setError(null);

      const response = await fetch("http://127.0.0.1:5000/api/news?limit=100");

      if (!response.ok) {
        throw new Error("Could not fetch news");
      }

      const data = await response.json();

      setNews(data.data);
    } catch (error) {
      setError(error.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    const loadNews = async () => {
      try {
        const response = await fetch(
          "http://127.0.0.1:5000/api/news?limit=100",
        );

        if (!response.ok) {
          throw new Error("Could not fetch news");
        }

        const data = await response.json();

        setNews(data.data);
      } catch (error) {
        setError(error.message);
      } finally {
        setLoading(false);
      }
    };

    loadNews();
  }, []);

  const filteredNews =
    selectedCategory === "All"
      ? news
      : news.filter((article) => article.category === selectedCategory);

  const selectedArticle =
    selectedArticleIndex !== null ? filteredNews[selectedArticleIndex] : null;

  const openArticle = (index) => {
    console.log("Opening article:", index);
    setSelectedArticleIndex(index);
  };

  const closeArticle = () => {
    setSelectedArticleIndex(null);
  };

  const previousArticle = () => {
    setSelectedArticleIndex((current) => {
      if (current === null || current <= 0) {
        return current;
      }

      return current - 1;
    });
  };

  const nextArticle = () => {
    setSelectedArticleIndex((current) => {
      if (current === null || current >= filteredNews.length - 1) {
        return current;
      }

      return current + 1;
    });
  };

  return (
    <div className="app">
      <Header onRefresh={fetchNews} />

      <main className="main-content">
        <FilterBar
          selectedCategory={selectedCategory}
          onCategoryChange={(category) => {
            setSelectedCategory(category);
            setSelectedArticleIndex(null);
          }}
        />

        {loading && <p>Loading news...</p>}

        {error && <p>Error: {error}</p>}

        {!loading && !error && (
          <section className="news-grid">
            {filteredNews.map((article, index) => (
              <NewsCard
                key={article.link || index}
                article={article}
                onClick={() => openArticle(index)}
              />
            ))}
          </section>
        )}
      </main>

      {selectedArticle && (
        <ArticleModal
          article={selectedArticle}
          hasPrevious={selectedArticleIndex > 0}
          hasNext={selectedArticleIndex < filteredNews.length - 1}
          onClose={closeArticle}
          onPrevious={previousArticle}
          onNext={nextArticle}
        />
      )}
    </div>
  );
}

export default App;
