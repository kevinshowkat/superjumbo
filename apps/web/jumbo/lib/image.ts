const THUMBNAILS = ["/static/images/placeholder.png"];

export const getThumbnailOrDefault = (thumbnail?: string | null): string => {
  if (thumbnail !== undefined && thumbnail !== null) {
    return thumbnail;
  }
  return THUMBNAILS[Math.floor(Math.random() * THUMBNAILS.length)];
};
