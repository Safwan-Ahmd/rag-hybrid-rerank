"""Advanced Hybrid retrieval pipeline: BM25 + dense -> RRF -> cross-encoder rerank."""
from rag import config
from rag.bm25 import BM25Index
from rag.fusion import reciprocal_rank_fusion
from rag.indexer import VectorIndex
from rag.reranker import Reranker


class HybridRetriever:
    def __init__(self, dense: VectorIndex):
        self.dense = dense
        self.bm25 = BM25Index(dense.chunks)   # cheap to rebuild, so it is not stored on disk
        self.reranker = Reranker(config.RERANK_MODEL)

    def retrieve(self, query: str, top_n: int = config.TOP_K) -> dict:
        """Return every stage so the pipeline can be inspected and demonstrated."""
        sparse_hits = self.bm25.search(query, config.CANDIDATES)
        dense_hits = self.dense.search(query, config.CANDIDATES)
        fused = reciprocal_rank_fusion([sparse_hits, dense_hits], k=config.RRF_K)
        final = self.reranker.rerank(query, fused, top_n)
        return {"sparse": sparse_hits, "dense": dense_hits, "fused": fused, "final": final}
