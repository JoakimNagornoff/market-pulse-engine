function NewsCard({ article }) {
  return (
    <article className="news-card">
      <div className="news-card-header">
        <span className="news-source">{article.source}</span>

        <span className="news-category">{article.category}</span>
      </div>

      <div className="news-card-content">
        <h2>{article.title}</h2>

        {article.published && <p className="news-date">{article.published}</p>}

        <a href={article.link} target="_blank" rel="noreferrer">
          Read article →
        </a>
      </div>
    </article>
  );
}

export default NewsCard;
