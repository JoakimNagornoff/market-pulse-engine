export function getArticleImage(article) {
  const image = article.image || "";

  const isImageUrl = /\.(jpg|jpeg|png|webp|gif)(\?.*)?$/i.test(image);

  if (isImageUrl) {
    return image;
  }

  if (!article.description) {
    return null;
  }

  const document = new DOMParser().parseFromString(
    article.description,
    "text/html",
  );

  const imageElement = document.querySelector("img");

  return imageElement?.src || null;
}
