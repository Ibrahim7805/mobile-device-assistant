
from rank_bm25 import BM25Okapi

from app.data.devices import DEVICE_DOCUMENTS


def tokenize(text: str) -> list[str]:
    return text.lower().split()


tokenized_documents = [
    tokenize(document)
    for document in DEVICE_DOCUMENTS
]

bm25 = BM25Okapi(tokenized_documents)


def bm25_search(query: str) -> list[int]:
    tokenized_query = tokenize(query)

    scores = bm25.get_scores(tokenized_query)

    ranked_indices = scores.argsort()[::-1]

    return ranked_indices.tolist()
