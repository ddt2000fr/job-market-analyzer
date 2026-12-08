import sys
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from load_corpus import ds, documents

TOP_K = 5


def get_query() -> str:
    if len(sys.argv) < 2:
        raise SystemExit('Usage: python baseline_search.py "your query"')
    return " ".join(sys.argv[1:]).strip()


def search(query: str, top_k: int = TOP_K):
    if not documents:
        print("No documents available to search.")
        return

    vectorizer = TfidfVectorizer(stop_words="english")
    doc_matrix = vectorizer.fit_transform(documents)
    query_vec = vectorizer.transform([query])

    scores = cosine_similarity(query_vec, doc_matrix).flatten()
    top_indices = scores.argsort()[::-1][:top_k]

    print(f'Query: "{query}"')
    for rank, idx in enumerate(top_indices, start=1):
        idx = int(idx)
        score = float(scores[idx])
        row = ds[idx]

        title = (row.get("position_title") or "Untitled").strip()
        company = (row.get("company_name") or "Unknown Company").strip()
        snippet = documents[idx].replace("\n", " ").strip()[:140]

        print(f"{rank}. (score {score:.3f}) {title} ({company}) - {snippet}...")


if __name__ == "__main__":
    query_text = get_query()
    search(query_text)