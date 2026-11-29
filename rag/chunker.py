"""Step 2 - Chunking: split each document into overlapping word windows."""


def chunk_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if not 0 <= overlap < chunk_size:
        raise ValueError("overlap must satisfy 0 <= overlap < chunk_size")
    words = text.split()
    if not words:
        return []
    step = chunk_size - overlap
    chunks = []
    for start in range(0, len(words), step):
        window = words[start:start + chunk_size]
        chunks.append(" ".join(window))
        if start + chunk_size >= len(words):
            break
    return chunks


def chunk_documents(docs: list[dict], chunk_size: int, overlap: int) -> list[dict]:
    """Return chunk dicts: {"id", "source", "chunk_no", "text"}."""
    chunks = []
    for doc in docs:
        for n, piece in enumerate(chunk_text(doc["text"], chunk_size, overlap)):
            chunks.append({
                "id": len(chunks),
                "source": doc["source"],
                "chunk_no": n,
                "text": piece,
            })
    return chunks
