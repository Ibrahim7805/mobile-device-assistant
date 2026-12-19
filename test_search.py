
from app.services.search import hybrid_search


query = "best phone for low light photography"

results = hybrid_search(query, k=3)

print(f"Query: {query}")
print("\nTop Search Results:\n")

for rank, (document, score) in enumerate(results, start=1):
    print(f"Rank: {rank}")
    print(f"Document: {document}")
    print(f"RRF Score: {score:.6f}")
    print("-" * 60)

