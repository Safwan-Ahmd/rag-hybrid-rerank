"""Post-retrieval re-ranking with a cross-encoder.

A bi-encoder (used for dense retrieval) embeds query and chunk separately.
A cross-encoder reads them TOGETHER, which is slower but much more accurate,
so it is applied only to the short fused candidate list.
"""
from sentence_transformers import CrossEncoder


class Reranker:
    def __init__(self, model_name: str):
        self.model = CrossEncoder(model_name)

    def rerank(self, query: str, hits: list[dict], top_n: int) -> list[dict]:
        if not hits:
            return []
        scores = self.model.predict([(query, h["text"]) for h in hits])
        ranked = []
        for hit, score in zip(hits, scores):
            item = dict(hit)
            item["rerank_score"] = float(score)
            ranked.append(item)
        ranked.sort(key=lambda h: -h["rerank_score"])
        return ranked[:top_n]
