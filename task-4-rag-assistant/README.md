# Task 4 — Retrieval-Based Maintenance Assistant (RAG)

## What it does

This module answers maintenance questions using four small, self-authored text documents in `documents/`. It loads and chunks the documents, embeds each chunk with Gemini, stores the text, vectors and source metadata in a persistent local Chroma database, retrieves the three nearest chunks for each question, and asks Gemini to answer from those chunks only. The CLI and Streamlit interface display the evidence and record each question, retrieved chunk, distance and answer in `logs/retrieval_logs.json`.

## Run

From the repository root, install the shared dependencies and add `GEMINI_API_KEY` to the root `.env` file (the same key used by Task 1):

```powershell
pip install -r requirements.txt
python "task-4-rag-assistant/main.py"
```

Run the command from the repository root. This task uses its own [requirements file](requirements.txt), documents, vector database, and log folder.

The Task 4 Streamlit interface is separate from Task 1's UI. Start it from the repository root in another terminal:

```powershell
python -m streamlit run "task-4-rag-assistant/streamlit_app.py" --server.port 8502
```

The first run embeds and stores the document chunks. Later runs reuse unchanged chunk IDs in `vector_db/`. Type `exit` to quit. `GEMINI_MODEL` and `GEMINI_EMBEDDING_MODEL` can override the defaults `gemini-3.5-flash-lite` and `gemini-embedding-001`.

## Architecture

```mermaid
flowchart LR
  D[Maintenance text documents] --> L[Document loader]
  L --> C[500 character chunks, 50 character overlap]
  C --> E[Gemini document embeddings]
  E --> V[(Persistent ChromaDB)]
  Q[User question] --> QE[Gemini query embedding]
  QE --> R[Top 3 cosine similarity retrieval]
  V --> R
  R --> G[Gemini answer grounded in retrieved context]
  R --> O[Display retrieved chunks and source]
  G --> O
  O --> J[JSON retrieval log]
```

## Design choices

- **Chunking:** 500 characters with 50 characters of overlap keeps the sample documents compact while preserving nearby context across boundaries. A paragraph or sentence boundary is preferred when it falls in the latter half of a chunk.
- **Embeddings:** `gemini-embedding-001` embeds both document chunks and queries, using retrieval-specific task types and a shared 768-dimensional output.
- **Vector store:** ChromaDB persists locally under `vector_db/`, and stores the text plus source filename and chunk index with each vector.
- **Retrieval:** Return up to three nearest chunks. The displayed cosine distance is a distance measure; smaller values indicate closer vectors.
- **Grounding:** The generation prompt limits the answer to the retrieved context and includes a fixed insufficient-evidence response. Prompting reduces unsupported answers but cannot guarantee perfect factuality.
- **Logging:** Each successful response logs the query, retrieved evidence, source metadata, distances and answer. No API key is logged.

## Example questions

- What should I inspect if a conveyor belt vibrates?
- What should happen before a hands-on repair?
- What are the motor warning signs that require stopping equipment?
- How often should belt tension and alignment be checked?
- Who invented the telephone? (Expected: the documents do not provide enough information.)

See [`sample_output.json`](sample_output.json) for an example answer with its retrieved evidence.
The distances in that sample are illustrative and will vary; [`sample_questions.md`](sample_questions.md) lists ten supported and unsupported question cases.
