from pathlib import Path


DOCUMENTS_DIR = Path(__file__).parent / "documents"


def load_documents(directory: Path = DOCUMENTS_DIR) -> list[dict[str, str]]:
    if not directory.exists():
        raise FileNotFoundError(f"Knowledge base folder not found: {directory}")

    documents = []
    for path in sorted(directory.glob("*.txt")):
        text = path.read_text(encoding="utf-8").strip()
        if text:
            documents.append({"source": path.name, "text": text})
    if not documents:
        raise ValueError(f"No non-empty .txt documents found in {directory}")
    return documents
