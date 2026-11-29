"""Step 5 - Generation: build a grounded prompt and ask a local LLM (Ollama).

If Ollama is not running, an extractive fallback returns the most relevant
sentences from the retrieved chunks, so the pipeline always works offline.
"""
import re

import requests

from rag.config import OLLAMA_MODEL, OLLAMA_URL

PROMPT_TEMPLATE = """You are a careful assistant. Answer the question using ONLY the context below.
If the context does not contain the answer, reply exactly: I don't know based on the provided documents.
Cite the passages you used with their numbers like [1] or [2]. Be concise.

Context:
{context}

Question: {question}
Answer:"""


def build_prompt(question: str, hits: list[dict]) -> str:
    context = "\n\n".join(f"[{i}] (source: {h['source']}) {h['text']}" for i, h in enumerate(hits, 1))
    return PROMPT_TEMPLATE.format(context=context, question=question)


def _tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9_]+", text.lower()))


def extractive_answer(question: str, hits: list[dict], n_sentences: int = 3) -> str:
    q_tokens = _tokens(question)
    scored = []
    for i, h in enumerate(hits, 1):
        for sent in re.split(r"(?<=[.!?])\s+", h["text"]):
            overlap = len(q_tokens & _tokens(sent))
            if overlap:
                scored.append((overlap, i, sent.strip()))
    scored.sort(key=lambda t: -t[0])
    if not scored:
        return "I don't know based on the provided documents."
    return " ".join(f"{s} [{i}]" for _, i, s in scored[:n_sentences])


def generate_answer(question: str, hits: list[dict]) -> tuple[str, str]:
    """Return (answer, generator_name)."""
    prompt = build_prompt(question, hits)
    try:
        resp = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False,
                  "options": {"temperature": 0.1}},
            timeout=180,
        )
        resp.raise_for_status()
        return resp.json()["response"].strip(), f"ollama:{OLLAMA_MODEL}"
    except Exception:
        return extractive_answer(question, hits), "extractive-fallback (Ollama not reachable)"
