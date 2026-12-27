# Task 4 production improvements

- Replace demonstration text with approved, versioned manufacturer and site documents, with access control and source citations at page/section level.
- Add document update detection, deletion handling, and an ingestion report so the index can be updated without silently replacing the whole collection.
- Evaluate chunk size, embedding model, top-k, and retrieval quality against a reviewed set of maintenance questions and expected supporting passages.
- Add a retrieval relevance threshold and a second grounding check before showing generated answers; route safety-critical questions to qualified personnel.
- Protect the LLM and embedding services with secrets management, request limits, monitoring, and operational error reporting.
- Add authentication, authorization, retention controls, and privacy review before storing user queries and retrieved passages in logs.
- Consider a managed vector database and reranking once collection size, availability, or concurrent usage requires them.
