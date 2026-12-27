# Technology trade-offs

| Choice | Alternative | Reason |
|---|---|---|
| Python CLI for Task 4 | Separate web UI | Keeps the RAG flow easy to inspect and run; Task 1 already has a Streamlit interface. |
| ChromaDB local persistence | Hosted vector service | Simple setup for a small assignment corpus and no separate service account. |
| Gemini embeddings and generation | Separate embedding and LLM providers | Reuses the existing Task 1 Gemini setup and a single embedding model for documents and queries. |
| Character chunking with overlap | Semantic or token-aware chunking | Small plain text documents make a deterministic 500/50 strategy straightforward to explain. |
| Top three nearest chunks | Larger context window of retrieved results | Keeps the answer evidence concise and inspectable for this small corpus. |

Task 1 uses Gemini for complaint classification and SQLite for complaint records. Task 4 uses ChromaDB for document vectors; these stores serve separate purposes.
