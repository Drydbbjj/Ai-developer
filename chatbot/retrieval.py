
import json
from pathlib import Path

from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# --------------------------------------------------
# 1. LOAD DOCUMENTS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_DIR
    / "data"
    / "documents"
    / "synthetic_documents.json"
)

with open(DATA_FILE, "r", encoding="utf-8") as file:
    documents = json.load(file)


# --------------------------------------------------
# 2. LOAD MULTILINGUAL EMBEDDING MODEL
# --------------------------------------------------

model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)


# --------------------------------------------------
# 3. PREPARE DOCUMENT TEXT
# --------------------------------------------------

texts = [
    f"{doc.get('college') or ''} "
    f"{doc.get('state') or ''} "
    f"{doc.get('quota') or ''} "
    f"{doc.get('doc_type') or ''} "
    f"{doc.get('session_year') or ''} "
    f"{doc.get('content') or ''}"
    for doc in documents
]


# --------------------------------------------------
# 4. BM25 KEYWORD RETRIEVAL
# --------------------------------------------------

tokenized_texts = [
    text.lower().split()
    for text in texts
]

bm25 = BM25Okapi(tokenized_texts)


# --------------------------------------------------
# 5. DENSE EMBEDDINGS
# --------------------------------------------------

document_embeddings = model.encode(
    texts,
    normalize_embeddings=True
)


# --------------------------------------------------
# 6. HYBRID RETRIEVAL
# --------------------------------------------------

def retrieve(
    query: str,
    session: str | None = None,
    top_k: int = 5
):
    """
    Hybrid retrieval using:
    - BM25 keyword search
    - Multilingual dense embeddings
    - Reciprocal Rank Fusion
    - Metadata-based ranking boosts
    - Academic session filtering
    """

    query_lower = query.lower()

    # BM25 scores
    query_tokens = query_lower.split()

    bm25_scores = bm25.get_scores(query_tokens)

    # Dense similarity scores
    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    )

    dense_scores = cosine_similarity(
        query_embedding,
        document_embeddings
    )[0]

    # Reciprocal Rank Fusion
    bm25_ranks = bm25_scores.argsort()[::-1]
    dense_ranks = dense_scores.argsort()[::-1]

    combined_scores = {}

    for rank, index in enumerate(bm25_ranks):
        combined_scores[index] = (
            combined_scores.get(index, 0)
            + 1 / (60 + rank + 1)
        )

    for rank, index in enumerate(dense_ranks):
        combined_scores[index] = (
            combined_scores.get(index, 0)
            + 1 / (60 + rank + 1)
        )

    # --------------------------------------------------
    # 7. FILTER BY ACADEMIC SESSION
    # --------------------------------------------------

    if session:
        combined_scores = {
            index: score
            for index, score in combined_scores.items()
            if (
                documents[index].get("session_year") == session
                or documents[index].get("session_year") is None
            )
        }

    # --------------------------------------------------
    # 8. METADATA-BASED RANKING BOOST
    # --------------------------------------------------

    for index in combined_scores:

        doc = documents[index]

        college = (doc.get("college") or "").lower()
        state = (doc.get("state") or "").lower()
        doc_type = (doc.get("doc_type") or "").lower()

        # Prioritize exact college matches
        if college and college in query_lower:
            combined_scores[index] += 0.05

        # Prioritize exact state matches
        if state and state in query_lower:
            combined_scores[index] += 0.05

        # Prioritize the requested document category
        if (
            doc_type == "bond_rule"
            and any(
                word in query_lower
                for word in ["bond", "penalty", "service", "rule"]
            )
        ):
            combined_scores[index] += 0.03

        if (
            doc_type == "fee_notice"
            and any(
                word in query_lower
                for word in ["fee", "fees", "tuition"]
            )
        ):
            combined_scores[index] += 0.03

    # --------------------------------------------------
    # 9. FINAL RANKING
    # --------------------------------------------------

    ranked = sorted(
        combined_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )[:top_k]

    return [
        {
            "document": documents[index],
            "score": round(score, 5)
        }
        for index, score in ranked
    ]


# --------------------------------------------------
# 10. TEST RETRIEVAL
# --------------------------------------------------

if __name__ == "__main__":

    test_queries = [
        (
            "Show the bond rule for Synthetic State A.",
            "2026-27"
        ),
        (
            "What is the tuition fee for Sunrise Medical College?",
            "2026-27"
        )
    ]

    for query, session in test_queries:

        print("\nQuery:", query)
        print("-" * 60)

        results = retrieve(
            query,
            session=session,
            top_k=5
        )

        for item in results:

            doc = item["document"]

            print(
                doc["doc_id"],
                "|",
                doc["doc_type"],
                "|",
                doc.get("college") or doc.get("state"),
                "| Score:",
                item["score"]
            )
