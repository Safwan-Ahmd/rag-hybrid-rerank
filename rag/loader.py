"""Step 1 - Document loading: read .txt, .md and .pdf files from a folder."""
import re
from pathlib import Path

from pypdf import PdfReader


def clean_text(text: str) -> str:
    """Normalise whitespace but keep paragraph breaks."""
    text = text.replace("\r\n", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def load_documents(folder: str) -> list[dict]:
    """Return a list of {"source": filename, "text": full_text}."""
    docs = []
    for path in sorted(Path(folder).rglob("*")):
        suffix = path.suffix.lower()
        if suffix in {".txt", ".md"}:
            text = path.read_text(encoding="utf-8", errors="ignore")
        elif suffix == ".pdf":
            reader = PdfReader(str(path))
            text = "\n".join((page.extract_text() or "") for page in reader.pages)
        else:
            continue
        text = clean_text(text)
        if text:
            docs.append({"source": path.name, "text": text})
    return docs
