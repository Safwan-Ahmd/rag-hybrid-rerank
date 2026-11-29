# Advanced Hybrid RAG: BM25 + Dense + RRF + Cross-Encoder Re-ranking

A complete **Advanced RAG** pipeline built from scratch in Python. It answers questions about a
small document collection (ROS 2 Jazzy notes) by combining **sparse keyword search (BM25)** with
**dense semantic search (FAISS)**, merging both rankings with **Reciprocal Rank Fusion**, then
**re-ranking** the candidates with a **cross-encoder** before a **local LLM (Ollama)** writes a
grounded, cited answer.

> Part of the *RAG and Power BI* assignment, Task 2, **Implementation 2 of 2**.
> Implementation 1 (Naive dense RAG): `rag-naive-dense`.

## Approach: Advanced Hybrid RAG

```mermaid
flowchart LR
  subgraph Indexing["Indexing (python main.py build)"]
    A[Documents .md/.txt/.pdf] --> B[Clean + Chunk<br/>120 words, 30 overlap]
    B --> C[Embed<br/>all-MiniLM-L6-v2]
    C --> D[(FAISS dense index)]
    B --> S[(BM25 index<br/>built at load time)]
  end
  subgraph Query["Query (python main.py ask)"]
    Q[Question] --> BM[BM25 top-10]
    Q --> DE[Dense top-10]
    S --> BM
    D --> DE
    BM --> R[Reciprocal Rank Fusion]
    DE --> R
    R --> X[Cross-encoder re-rank<br/>ms-marco-MiniLM-L-6-v2]
    X --> G[Prompt: top-4 context + question]
    G --> H[Ollama LLM<br/>llama3.2:3b]
    H --> I[Grounded answer + citations]
  end
```

| Stage | What happens | File |
|---|---|---|
| Load + Chunk | Same loader and sliding-window chunker as Implementation 1 | `rag/loader.py`, `rag/chunker.py` |
| Dense retrieval | Normalised MiniLM embeddings, FAISS cosine search (finds *meaning*) | `rag/indexer.py` |
| Sparse retrieval | BM25 over the same chunks (finds *exact keywords* like `symlink-install`) | `rag/bm25.py` |
| Fusion | RRF: `score(d) = sum 1/(60 + rank)` merges two lists whose raw scores are not comparable | `rag/fusion.py` |
| Re-rank | Cross-encoder reads (query, chunk) together and re-orders the candidates | `rag/reranker.py` |
| Generate | Grounded prompt to Ollama, extractive fallback if Ollama is offline | `rag/generator.py` |
| Evaluate | Compares dense vs BM25 vs hybrid vs hybrid + rerank (Hit@k, MRR) | `evaluate.py` |

**How it differs from Implementation 1 (Naive RAG):** Naive RAG uses a single dense retriever and
passes its top-k straight to the LLM. This version adds three improvements from the Advanced RAG
paradigm: hybrid sparse + dense retrieval, rank fusion, and post-retrieval cross-encoder re-ranking.
`python main.py ask ...` prints the ranking after **each stage**, so you can see the pipeline
working. `python evaluate.py` measures the gain on the labelled questions.

## Document collection

`data/` holds the same 9 short ROS 2 Jazzy Markdown documents as Implementation 1, so the two
approaches can be compared fairly. Replace them with your own `.pdf`/`.md`/`.txt` files and re-run `build` to use another collection.

## Requirements

* Python 3.10+ (tested on Ubuntu 24.04)
* About 600 MB disk for libraries and the two small models (downloaded on first run)
* Optional: [Ollama](https://ollama.com) for LLM answers (no API key needed)

## Setup

```bash
git clone https://github.com/<your-username>/rag-hybrid-rerank.git
cd rag-hybrid-rerank

python3 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Optional: local LLM with Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh     # Linux; see ollama.com for Windows/macOS
ollama pull llama3.2:3b
```

Without Ollama the program still runs and prints an **extractive** answer built from the re-ranked chunks.

## Run

```bash
python main.py build                                   # load -> chunk -> embed -> index
python main.py ask "What does the symlink-install option of colcon do?"
python main.py demo                                    # runs the first 3 sample questions
python main.py chat                                    # interactive mode
python evaluate.py                                     # dense vs BM25 vs hybrid vs hybrid+rerank
python -m pytest -q                                    # unit tests (RRF, BM25, chunker)
```

## Configuration (environment variables)

| Variable | Default | Meaning |
|---|---|---|
| `RAG_DATA_DIR` | `data` | Folder with documents |
| `RAG_CHUNK_SIZE` / `RAG_CHUNK_OVERLAP` | `120` / `30` | Words per chunk / overlap |
| `RAG_CANDIDATES` | `10` | Candidates taken from each retriever |
| `RAG_RRF_K` | `60` | RRF constant |
| `RAG_TOP_K` | `4` | Chunks kept after re-ranking and sent to the LLM |
| `RAG_EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Dense embedding model |
| `RAG_RERANK_MODEL` | `cross-encoder/ms-marco-MiniLM-L-6-v2` | Cross-encoder |
| `OLLAMA_MODEL` / `OLLAMA_URL` | `llama3.2:3b` / `http://localhost:11434` | Local LLM |

## Project structure

```
rag-hybrid-rerank/
├── data/               # document collection
├── eval/questions.json # labelled evaluation questions
├── rag/                # loader, chunker, indexer, bm25, fusion, reranker, hybrid, generator
├── tests/              # unit tests
├── main.py             # CLI: build / ask / chat / demo (prints every stage)
├── evaluate.py         # compares the four retrieval strategies
└── requirements.txt
```

## Limitations

* Cross-encoder re-ranking adds latency (small here because only about 20 candidates are scored).
* No query rewriting, graph retrieval or self-verification of the final answer.
* BM25 is rebuilt in memory at start-up (fast for small collections; use a persistent index for large ones).

## License

MIT
