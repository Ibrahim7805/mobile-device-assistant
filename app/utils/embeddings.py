
import numpy as np
from sentence_transformers import SentenceTransformer

from app.data.devices import DEVICE_DOCUMENTS


# Load the embedding model once
model = SentenceTransformer("BAAI/bge-small-en-v1.5")


# Convert all documents into normalized embeddings
document_embeddings = model.encode(
    DEVICE_DOCUMENTS,
    convert_to_numpy=True,
    normalize_embeddings=True
)


def dense_search(query: str) -> list[int]:
    query_embedding = model.encode(
        query,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    # Calculate cosine similarity using dot product
    scores = np.dot(document_embeddings, query_embedding)

    # Sort documents by similarity
    ranked_indices = np.argsort(scores)[::-1]

    return ranked_indices.tolist()
