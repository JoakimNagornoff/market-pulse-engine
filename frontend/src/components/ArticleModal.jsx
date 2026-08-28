import { stripHtml } from "../utils/text";
import { formatPublishedDate } from "../utils/date";
import { getArticleImage } from "../utils/image";
export default function ArticleModal({
  article,
  hasPrevious,
  hasNext,
  onClose,
  onPrevious,
  onNext,
}) {
  const image = getArticleImage(article);
  return (
    <div className="article-modal-backdrop" onClick={onClose}>
      <div
        className="article-modal"
        onClick={(event) => event.stopPropagation()}
      >
        <div className="article-modal-header">
          <span>{article.source}</span>

          <button onClick={onClose}>✕</button>
        </div>

        <div className="article-modal-image-wrapper">
          {image ? (
            <img
              className="article-modal-image"
              src={image}
              alt={article.title}
            />
          ) : (
            <div className="article-modal-image-placeholder">
              <span>{article.source}</span>
            </div>
          )}
        </div>

        <div className="article-modal-content">
          <span className="article-category">{article.category}</span>

          <h1>{article.title}</h1>

          {article.published && (
            <p className="article-date">
              {" "}
              {formatPublishedDate(article.published)}
            </p>
          )}

          {article.description && (
            <p className="article-description">
              {stripHtml(article.description)}
            </p>
          )}

          <a
            href={article.link}
            target="_blank"
            rel="noreferrer"
            className="article-original-link"
          >
            Open original ↗
          </a>
        </div>

        <div className="article-modal-navigation">
          <button onClick={onPrevious} disabled={!hasPrevious}>
            ← Previous
          </button>

          <button onClick={onNext} disabled={!hasNext}>
            Next →
          </button>
        </div>
      </div>
    </div>
  );
}
