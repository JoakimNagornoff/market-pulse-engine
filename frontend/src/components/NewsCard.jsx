import { getArticleImage } from "../utils/image";
import { formatPublishedDate } from "../utils/date";

function NewsCard({ article, onClick }) {
  const image = getArticleImage(article);

  return (
    <article className="news-card" onClick={onClick}>
      <div className="news-card-header">
        <span className="news-source">{article.source}</span>

        <span className="news-category">{article.category}</span>
      </div>

      <div className="news-card-image-wrapper">
        {image ? (
          <img className="news-card-image" src={image} alt={article.title} />
        ) : (
          <div className="news-card-image-placeholder">{article.source}</div>
        )}
      </div>

      <div className="news-card-content">
        <h2>{article.title}</h2>

        {article.published && (
          <p className="news-date">{formatPublishedDate(article.published)}</p>
        )}
      </div>
    </article>
  );
}

export default NewsCard;
