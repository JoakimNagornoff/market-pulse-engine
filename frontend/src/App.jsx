import { useEffect, useState } from "react";
import Header from "./components/Header";
import FilterBar from "./components/FilterBar";
import NewsCard from "./components/NewsCard";
import "./App.css";

function App() {
  const [news, setNews] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState("All");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchNews = async () => {
    try {
      setLoading(true);
      setError(null);

      const response = await fetch("http://127.0.0.1:5000/api/news");

      if (!response.ok) {
        throw new Error("Could not fetch news");
      }

      const data = await response.json();

      setNews(data.articles);
    } catch (error) {
      setError(error.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    const loadNews = async () => {
      try {
        const response = await fetch("http://127.0.0.1:5000/api/news");

        if (!response.ok) {
          throw new Error("Could not fetch news");
        }

        const data = await response.json();

        setNews(data.articles);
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

  return (
    <div className="app">
      <Header onRefresh={fetchNews} />

      <main className="main-content">
        <FilterBar
          selectedCategory={selectedCategory}
          onCategoryChange={setSelectedCategory}
        />

        {loading && <p>Loading news...</p>}

        {error && <p>Error: {error}</p>}

        {!loading && !error && (
          <section className="news-grid">
            {filteredNews.map((article, index) => (
              <NewsCard key={index} article={article} />
            ))}
          </section>
        )}
      </main>
    </div>
  );
}

export default App;
