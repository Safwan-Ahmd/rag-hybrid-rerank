"""Command line interface for the Advanced Hybrid RAG pipeline (BM25 + dense + RRF + rerank).

    python main.py build            # load -> chunk -> embed -> index
    python main.py ask "question"   # retrieve -> generate
    python main.py chat             # interactive loop
    python main.py demo             # run the sample questions
"""
import argparse
import json
import sys

from rag import config
from rag.chunker import chunk_documents
from rag.generator import generate_answer
from rag.hybrid import HybridRetriever
from rag.indexer import VectorIndex
from rag.loader import load_documents


def cmd_build() -> None:
    docs = load_documents(config.DATA_DIR)
    if not docs:
        sys.exit(f"No .txt/.md/.pdf files found in '{config.DATA_DIR}'.")
    print(f"[1/3] Loaded {len(docs)} documents from '{config.DATA_DIR}'")
    chunks = chunk_documents(docs, config.CHUNK_SIZE, config.CHUNK_OVERLAP)
    print(f"[2/3] Created {len(chunks)} chunks (size={config.CHUNK_SIZE} words, overlap={config.CHUNK_OVERLAP})")
    index = VectorIndex(config.EMBED_MODEL)
    index.build(chunks)
    index.save(config.INDEX_DIR)
    print(f"[3/3] Embedded with '{config.EMBED_MODEL}', saved FAISS index to '{config.INDEX_DIR}' (BM25 index is rebuilt at load time)")


def show(title: str, hits: list[dict], score_key: str, n: int = 5) -> None:
    print(f"\n{title}")
    for i, h in enumerate(hits[:n], 1):
        print(f"  {i}. {score_key}={h[score_key]:.4f}  {h['source']} (chunk {h['chunk_no']})")


def answer(retriever: HybridRetriever, question: str, k: int, verbose: bool = True) -> None:
    stages = retriever.retrieve(question, k)
    print(f"\nQuestion: {question}")
    if verbose:
        show("Stage 1a - BM25 (sparse) top results:", stages["sparse"], "score")
        show("Stage 1b - Dense (FAISS) top results:", stages["dense"], "score")
        show("Stage 2  - After Reciprocal Rank Fusion:", stages["fused"], "rrf_score")
    show(f"Stage 3  - After cross-encoder re-ranking (top-{k} sent to LLM):", stages["final"], "rerank_score", k)
    text, gen = generate_answer(question, stages["final"])
    print(f"\nAnswer ({gen}):\n{text}\n" + "-" * 70)


def load_retriever() -> HybridRetriever:
    try:
        dense = VectorIndex.load(config.INDEX_DIR)
    except Exception:
        sys.exit("Index not found. Run:  python main.py build")
    return HybridRetriever(dense)


def main() -> None:
    parser = argparse.ArgumentParser(description="Advanced Hybrid RAG")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build")
    ask = sub.add_parser("ask")
    ask.add_argument("question")
    ask.add_argument("-k", type=int, default=config.TOP_K)
    sub.add_parser("chat")
    sub.add_parser("demo")
    args = parser.parse_args()

    if args.cmd == "build":
        cmd_build()
    elif args.cmd == "ask":
        answer(load_retriever(), args.question, args.k)
    elif args.cmd == "chat":
        retriever = load_retriever()
        print("Type a question (empty line to quit).")
        while True:
            q = input("\n> ").strip()
            if not q:
                break
            answer(retriever, q, config.TOP_K)
    elif args.cmd == "demo":
        retriever = load_retriever()
        with open("eval/questions.json", encoding="utf-8") as f:
            for item in json.load(f)[:3]:
                answer(retriever, item["question"], config.TOP_K)


if __name__ == "__main__":
    main()
