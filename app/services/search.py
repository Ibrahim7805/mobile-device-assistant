
from typing import List, Tuple

from app.data.devices import DEVICE_DOCUMENTS
from app.utils.bm25_index import bm25_search
from app.utils.embeddings import dense_search


def hybrid_search(
    query: str,
    k: int = 3
) -> List[Tuple[str, float]]:

    if not query.strip():
        raise ValueError("Search query cannot be empty.")

    if k < 1:
        raise ValueError("k must be greater than zero.")

    # Get ranked document indices
    sparse_ranking = bm25_search(query)
    dense_ranking = dense_search(query)

    # RRF configuration
    rrf_constant = 60
    rrf_scores = {}

    # Calculate RRF scores from BM25 ranking
    for rank, doc_index in enumerate(sparse_ranking, start=1):
        rrf_scores[doc_index] = (
            rrf_scores.get(doc_index, 0)
            + 1 / (rrf_constant + rank)
        )

    # Calculate RRF scores from Dense ranking
    for rank, doc_index in enumerate(dense_ranking, start=1):
        rrf_scores[doc_index] = (
            rrf_scores.get(doc_index, 0)
            + 1 / (rrf_constant + rank)
        )

    # Sort documents by fused RRF score
    ranked_documents = sorted(
        rrf_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    # Return top-k documents with their RRF scores
    results = [
        (DEVICE_DOCUMENTS[doc_index], score)
        for doc_index, score in ranked_documents[:k]
    ]

    return results
