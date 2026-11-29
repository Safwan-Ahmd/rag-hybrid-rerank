"""Sparse retriever: BM25 over the same chunks (exact keyword matching)."""
import re

from rank_bm25 import BM25Okapi

STOPWORDS = {"the", "a", "an", "is", "are", "of", "to", "in", "on", "and", "or", "do", "does",
             "how", "what", "i", "my", "it", "for", "with", "as", "be", "can", "which", "when"}


def tokenize(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9_]+", text.lower()) if t not in STOPWORDS]


class BM25Index:
    def __init__(self, chunks: list[dict]):
        self.chunks = chunks
        self.doc_tokens = [tokenize(c["text"]) for c in chunks]
        self.bm25 = BM25Okapi(self.doc_tokens)

    def search(self, query: str, k: int) -> list[dict]:
        q_tokens = tokenize(query)
        scores = self.bm25.get_scores(q_tokens)
        order = sorted(range(len(scores)), key=lambda i: -scores[i])[:k]
        hits = []
        for i in order:
            if not set(q_tokens) & set(self.doc_tokens[i]):
                continue  # no query term appears in this chunk
            hit = dict(self.chunks[i])
            hit["score"] = float(scores[i])
            hits.append(hit)
        return hits
