"""Compare retrieval quality of: dense only, BM25 only, hybrid (RRF), hybrid + rerank.

Metric: Hit@k and MRR on eval/questions.json (hit = expected source file in the top-k).
"""
import json

from rag import config
from rag.hybrid import HybridRetriever
from rag.indexer import VectorIndex


def score(rankings: list[list[str]], expected: list[str], k: int) -> tuple[float, float]:
    hits, rr = 0, 0.0
    for sources, exp in zip(rankings, expected):
        sources = sources[:k]
        if exp in sources:
            hits += 1
            rr += 1.0 / (sources.index(exp) + 1)
    n = len(expected)
    return hits / n, rr / n


def main() -> None:
    retriever = HybridRetriever(VectorIndex.load(config.INDEX_DIR))
    with open("eval/questions.json", encoding="utf-8") as f:
        items = json.load(f)
    expected = [i["expected_source"] for i in items]
    k = config.TOP_K
    runs = {"dense": [], "bm25": [], "hybrid (RRF)": [], "hybrid + rerank": []}
    for item in items:
        s = retriever.retrieve(item["question"], k)
        runs["dense"].append([h["source"] for h in s["dense"]])
        runs["bm25"].append([h["source"] for h in s["sparse"]])
        runs["hybrid (RRF)"].append([h["source"] for h in s["fused"]])
        runs["hybrid + rerank"].append([h["source"] for h in s["final"]])
    print(f"{'method':<18} Hit@{k}   MRR")
    for name, rankings in runs.items():
        hit, mrr = score(rankings, expected, k)
        print(f"{name:<18} {hit:.2f}    {mrr:.3f}")


if __name__ == "__main__":
    main()
