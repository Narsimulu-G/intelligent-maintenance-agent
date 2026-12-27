from chunking import chunk_documents
from document_loader import load_documents
from embeddings import embed_query
from vector_store import index_chunks, retrieve


def build_index() -> int:
    chunks = chunk_documents(load_documents())
    return index_chunks(chunks)


def retrieve_for_query(question: str, top_k: int = 3) -> list[dict]:
    if not question.strip():
        raise ValueError("Question cannot be empty.")
    return retrieve(embed_query(question.strip()), top_k=top_k)
