import hashlib
from pathlib import Path

import chromadb

from embeddings import embed_documents

VECTOR_DB_DIR = Path(__file__).parent / "vector_db"
COLLECTION_NAME = "maintenance_documents"


def _chunk_id(chunk: dict) -> str:
    digest = hashlib.sha256(chunk["text"].encode("utf-8")).hexdigest()[:16]
    return f"{chunk['source']}:{chunk['chunk_index']}:{digest}"


def get_collection():
    client = chromadb.PersistentClient(path=str(VECTOR_DB_DIR))
    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )


def index_chunks(chunks: list[dict]) -> int:
    collection = get_collection()
    ids = [_chunk_id(chunk) for chunk in chunks]
    existing = collection.get(include=["metadatas"])["ids"]
    stale_ids = [item for item in existing if item not in set(ids)]
    if stale_ids:
        collection.delete(ids=stale_ids)
    existing_set = set(collection.get(include=["metadatas"])["ids"])
    missing = [
        (index, chunk)
        for index, chunk in enumerate(chunks)
        if ids[index] not in existing_set
    ]
    if missing:
        selected_chunks = [item[1] for item in missing]
        vectors = embed_documents([chunk["text"] for chunk in selected_chunks])
        collection.add(
            ids=[ids[i] for i, _ in missing],
            documents=[chunk["text"] for chunk in selected_chunks],
            metadatas=[{
                "source": chunk["source"],
                "chunk_index": chunk["chunk_index"],
            } for chunk in selected_chunks],
            embeddings=vectors,
        )
    return collection.count()


def retrieve(query_vector: list[float], top_k: int = 3) -> list[dict]:
    if top_k < 1:
        raise ValueError("top_k must be at least 1.")
    collection = get_collection()
    if collection.count() == 0:
        raise ValueError("The vector database is empty. Index the documents first.")
    result = collection.query(
        query_embeddings=[query_vector],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"],
    )
    return [
        {
            "text": text,
            "source": metadata["source"],
            "chunk_index": metadata["chunk_index"],
            "distance": float(distance),
        }
        for text, metadata, distance in zip(
            result["documents"][0], result["metadatas"][0], result["distances"][0]
        )
    ]
