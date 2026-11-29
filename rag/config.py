"""Central configuration. Every value can be overridden with an environment variable."""
import os

DATA_DIR = os.getenv("RAG_DATA_DIR", "data")
INDEX_DIR = os.getenv("RAG_INDEX_DIR", "index_store")

EMBED_MODEL = os.getenv("RAG_EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

CHUNK_SIZE = int(os.getenv("RAG_CHUNK_SIZE", "120"))      # words per chunk
CHUNK_OVERLAP = int(os.getenv("RAG_CHUNK_OVERLAP", "30"))  # words shared between neighbours
TOP_K = int(os.getenv("RAG_TOP_K", "4"))  # chunks kept after re-ranking

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")

# --- Hybrid retrieval settings ---
RERANK_MODEL = os.getenv("RAG_RERANK_MODEL", "cross-encoder/ms-marco-MiniLM-L-6-v2")
CANDIDATES = int(os.getenv("RAG_CANDIDATES", "10"))  # candidates taken from EACH retriever
RRF_K = int(os.getenv("RAG_RRF_K", "60"))            # RRF constant
