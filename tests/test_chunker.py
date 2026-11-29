import pytest

from rag.chunker import chunk_documents, chunk_text
from rag.generator import extractive_answer


def test_overlap_and_coverage():
    text = " ".join(f"w{i}" for i in range(100))
    chunks = chunk_text(text, chunk_size=40, overlap=10)
    assert chunks[0].split()[-10:] == chunks[1].split()[:10]
    assert chunks[-1].split()[-1] == "w99"


def test_short_text_single_chunk():
    assert chunk_text("a b c", 50, 10) == ["a b c"]


def test_invalid_params():
    with pytest.raises(ValueError):
        chunk_text("a b c", 5, 5)


def test_chunk_documents_metadata():
    out = chunk_documents([{"source": "x.md", "text": "a b c d e f"}], 3, 1)
    assert out[0]["source"] == "x.md" and [c["id"] for c in out] == list(range(len(out)))


def test_extractive_fallback():
    hits = [{"source": "s", "text": "Colcon builds workspaces. Cats are nice."}]
    assert "Colcon" in extractive_answer("what does colcon build", hits)
