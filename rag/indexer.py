"""Step 3 - Embedding and indexing with sentence-transformers + FAISS."""
import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


class VectorIndex:
    def __init__(self, model_name: str):
        self.model_name = model_name
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.chunks: list[dict] = []

    def _embed(self, texts: list[str]) -> np.ndarray:
        vectors = self.model.encode(texts, normalize_embeddings=True, show_progress_bar=False)
        return np.asarray(vectors, dtype="float32")

    def build(self, chunks: list[dict]) -> None:
        self.chunks = chunks
        vectors = self._embed([c["text"] for c in chunks])
        # Vectors are L2-normalised, so inner product == cosine similarity.
        self.index = faiss.IndexFlatIP(vectors.shape[1])
        self.index.add(vectors)

    def save(self, folder: str) -> None:
        path = Path(folder)
        path.mkdir(parents=True, exist_ok=True)
        faiss.write_index(self.index, str(path / "faiss.index"))
        meta = {"model_name": self.model_name, "chunks": self.chunks}
        (path / "chunks.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

    @classmethod
    def load(cls, folder: str) -> "VectorIndex":
        path = Path(folder)
        meta = json.loads((path / "chunks.json").read_text(encoding="utf-8"))
        obj = cls(meta["model_name"])
        obj.index = faiss.read_index(str(path / "faiss.index"))
        obj.chunks = meta["chunks"]
        return obj

    def search(self, query: str, k: int) -> list[dict]:
        """Return the top-k chunks with a 'score' (cosine similarity)."""
        k = min(k, len(self.chunks))
        scores, ids = self.index.search(self._embed([query]), k)
        hits = []
        for score, idx in zip(scores[0], ids[0]):
            if idx < 0:
                continue
            hit = dict(self.chunks[idx])
            hit["score"] = float(score)
            hits.append(hit)
        return hits
