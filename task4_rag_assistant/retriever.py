from .config import CHUNK_OVERLAP, CHUNK_SIZE, DOCUMENTS_DIR, TOP_K
from .chunking import chunk_text
from .document_loader import load_documents
from .vector_store import replace_documents, search


def ingest() -> int:
    records = []
    for document in load_documents(DOCUMENTS_DIR):
        for index, text in enumerate(
            chunk_text(document["text"], CHUNK_SIZE, CHUNK_OVERLAP)
        ):
            records.append(
                {"id": f'{document["source"]}:{index}', "text": text,
                 "source": document["source"]}
            )
    return replace_documents(records)


def retrieve(question: str) -> list[dict]:
    return search(question, TOP_K)
