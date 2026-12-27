from pathlib import Path


def load_documents(directory: Path) -> list[dict[str, str]]:
    """Load UTF-8 text files with source names preserved as metadata."""
    if not directory.exists():
        raise FileNotFoundError(f"Documents directory not found: {directory}")

    documents = []
    for path in sorted(directory.glob("*.txt")):
        text = path.read_text(encoding="utf-8").strip()
        if text:
            documents.append({"text": text, "source": path.name})
    if not documents:
        raise ValueError(f"No non-empty .txt documents found in {directory}")
    return documents
