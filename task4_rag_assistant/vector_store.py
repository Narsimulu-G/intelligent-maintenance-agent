import chromadb

from .config import COLLECTION_NAME, VECTOR_DB_DIR
from .embeddings import embed_texts


def _collection():
    client = chromadb.PersistentClient(path=str(VECTOR_DB_DIR))
    return client.get_or_create_collection(
        name=COLLECTION_NAME, metadata={"hnsw:space": "cosine"}
    )


def replace_documents(records: list[dict[str, str]]) -> int:
    collection = _collection()
    existing = collection.get(include=[])
    if existing["ids"]:
        collection.delete(ids=existing["ids"])
    vectors = embed_texts([record["text"] for record in records])
    collection.add(
        ids=[record["id"] for record in records],
        documents=[record["text"] for record in records],
        metadatas=[{"source": record["source"]} for record in records],
        embeddings=vectors,
    )
    return len(records)


def search(query: str, top_k: int = 3) -> list[dict]:
    collection = _collection()
    if collection.count() == 0:
        raise ValueError("Knowledge base is empty. Run the ingest command first.")
    result = collection.query(
        query_embeddings=embed_texts([query]),
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"],
    )
    return [
        {"text": text, "source": metadata["source"], "distance": distance}
        for text, metadata, distance in zip(
            result["documents"][0], result["metadatas"][0], result["distances"][0]
        )
    ]
