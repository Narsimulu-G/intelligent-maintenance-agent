from sentence_transformers import SentenceTransformer

from .config import EMBEDDING_MODEL

_model = None


def embed_texts(texts: list[str]):
    """Create normalized semantic vectors using the same model for queries/docs."""
    global _model
    if _model is None:
        _model = SentenceTransformer(EMBEDDING_MODEL)
    return _model.encode(texts, normalize_embeddings=True).tolist()
