# Task 4 assumptions

- The three included UTF-8 text files are the full demonstration knowledge base and are self-created examples.
- Source filenames are sufficient metadata for this small collection; no page-level metadata is available.
- Each file is split into character-sized chunks with overlap. Short files may produce one chunk.
- The assistant should only answer from retrieved text. If the retrieved text does not contain the answer, it should state that the knowledge base is insufficient.
- Gemini credentials and network access are available when a question is answered. Document loading, embedding, and vector search run locally after the embedding model has been downloaded.
- The local ChromaDB collection is rebuilt from the current documents whenever `ingest` runs.
