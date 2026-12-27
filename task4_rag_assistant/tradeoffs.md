# Task 4 trade-offs

| Choice | Alternative | Reason |
|---|---|---|
| Sentence Transformers local embeddings | Hosted embedding API | No embedding API key or per-request embedding call; initial model download and local resources are required. |
| ChromaDB persistent local collection | Managed vector database | Simple reproducible local assignment setup; not intended for multi-user production serving. |
| Plain text files and a small custom chunker | PDF loaders and a framework splitter | Easy to inspect and explain for three short sources; PDF/page parsing is outside this basic example. |
| Gemini through `google-genai` | Another hosted or local LLM | Reuses the repository's Task 1 provider dependency and a simple supported SDK call. |
| Top 3 cosine-distance results | Reranking or hybrid search | Clear baseline for a small knowledge base; no lexical search or reranking is included. |
