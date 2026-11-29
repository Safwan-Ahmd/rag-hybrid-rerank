"""Reciprocal Rank Fusion (Cormack et al., 2009).

RRF(d) = sum over rankings r of 1 / (k + rank_r(d)),  rank starting at 1.
It merges ranked lists without needing comparable scores (BM25 and cosine scores
live on different scales, so adding raw scores would be wrong).
"""


def reciprocal_rank_fusion(rankings: list[list[dict]], k: int = 60) -> list[dict]:
    fused: dict[int, float] = {}
    by_id: dict[int, dict] = {}
    for ranking in rankings:
        for rank, hit in enumerate(ranking, start=1):
            fused[hit["id"]] = fused.get(hit["id"], 0.0) + 1.0 / (k + rank)
            by_id.setdefault(hit["id"], hit)
    ordered = sorted(fused, key=lambda cid: -fused[cid])
    results = []
    for cid in ordered:
        item = dict(by_id[cid])
        item["rrf_score"] = fused[cid]
        results.append(item)
    return results
