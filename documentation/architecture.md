# Architecture

## Task 1 — Intelligent Maintenance Agent

```mermaid
flowchart LR
  U[Employee complaint] --> C[Gemini classification and priority]
  C --> V[Validate categories and priorities]
  V --> DB[(SQLite maintenance complaints)]
  DB --> R[Display saved record]
```

`task-1-maintenance-agent/main.py` provides the CLI, and `task-1-maintenance-agent/app.py` provides its Streamlit interface. `classifier.py` calls Gemini, `models.py` validates the complaint result, and `database.py` stores and retrieves complaint records.

## Task 4 — Retrieval-Based AI Assistant

```mermaid
flowchart LR
  D[Text maintenance documents] --> L[Load and chunk]
  L --> E[Gemini embeddings]
  E --> V[(ChromaDB vectors and metadata)]
  Q[Question] --> QE[Gemini query embedding]
  QE --> S[Similarity search]
  V --> S
  S --> G[Gemini grounded answer]
  S --> P[Display and log evidence]
  G --> P
```

Task 4 can run with `python "task-4-rag-assistant/main.py"` or `python -m streamlit run "task-4-rag-assistant/streamlit_app.py"`. The generated local vector database is synchronized from the tracked documents as needed.
