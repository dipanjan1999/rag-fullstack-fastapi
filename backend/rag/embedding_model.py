# rag/embedding_model.py

from sentence_transformers import SentenceTransformer

from config import EMBED_MODEL

print("\nLoading embedding model...")

embedding_model = SentenceTransformer(
    EMBED_MODEL
)

print("\nEmbedding model loaded!")