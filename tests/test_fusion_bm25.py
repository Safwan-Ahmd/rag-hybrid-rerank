from rag.bm25 import BM25Index, tokenize
from rag.fusion import reciprocal_rank_fusion


def h(i):
    return {"id": i, "source": "s", "chunk_no": i, "text": f"chunk {i}"}


def test_rrf_prefers_docs_ranked_well_in_both_lists():
    sparse = [h(1), h(2), h(3)]
    dense = [h(2), h(4), h(1)]
    fused = reciprocal_rank_fusion([sparse, dense], k=60)
    assert fused[0]["id"] in (1, 2)
    ids = [x["id"] for x in fused]
    assert set(ids) == {1, 2, 3, 4} and len(ids) == 4


def test_rrf_score_formula():
    fused = reciprocal_rank_fusion([[h(1)], [h(1)]], k=60)
    assert abs(fused[0]["rrf_score"] - 2 / 61) < 1e-9


def test_bm25_finds_exact_keyword():
    chunks = [
        {"id": 0, "source": "a", "chunk_no": 0, "text": "use colcon build to compile the workspace"},
        {"id": 1, "source": "b", "chunk_no": 0, "text": "services give request and response communication"},
    ]
    hits = BM25Index(chunks).search("colcon build", 2)
    assert hits and hits[0]["id"] == 0


def test_tokenize_drops_stopwords():
    assert tokenize("How do I use the colcon") == ["use", "colcon"]
