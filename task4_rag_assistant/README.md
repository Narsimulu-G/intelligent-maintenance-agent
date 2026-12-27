# Task 4 — Retrieval-Based AI Assistant (RAG Basics)

This CLI assistant answers maintenance questions using a small local knowledge base. It loads `.txt` documents, splits them into overlapping chunks, embeds the chunks with a local Sentence Transformers model, stores them in persistent ChromaDB, retrieves the closest passages, and asks Gemini to answer using only those passages. Each response prints its sources and is logged with the retrieved text.

## Requirements and setup

- Python 3.10 or newer
- Internet access the first time the embedding model is downloaded, and for Gemini requests
- A Gemini API key for answer generation

From the repository root, activate the same virtual environment used for Task 1 and install this task's dependencies:

```powershell
python -m pip install -r task4_rag_assistant/requirements.txt
```

Create or update the repository-root `.env` file:

```dotenv
GEMINI_API_KEY=your_gemini_api_key
```

The existing root `.gitignore` excludes `.env`. Do not commit API keys.

## Use

Run commands from the repository root so Python can find the package:

```powershell
# Split and embed all documents, then replace the current local collection
python -m task4_rag_assistant.main ingest

# Retrieve and answer a question
python -m task4_rag_assistant.main ask "What should I check if a conveyor belt vibrates?"
```

Ingestion creates `task4_rag_assistant/vector_db/` locally. The first run downloads `sentence-transformers/all-MiniLM-L6-v2`; subsequent runs reuse the local model and vector database. Re-run ingestion after changing the source documents.

Example questions:

- What should I check if a conveyor belt vibrates?
- What must happen before maintenance work starts?
- Who can perform electrical motor repairs?
- What is the motor's maximum operating temperature? (The documents do not specify a limit; the assistant should say that there is not enough information.)
- Who invented the telephone? (Outside the knowledge base.)

The terminal displays the retrieved source filename, cosine distance, and passage before the generated answer. Interactions are appended as JSON Lines to `task4_rag_assistant/logs/retrieval_logs.jsonl`.

## Architecture

```mermaid
flowchart LR
    A[Maintenance text files] --> B[Load and preserve source metadata]
    B --> C[500 character chunks with 75 character overlap]
    C --> D[Sentence Transformers embeddings]
    D --> E[Persistent ChromaDB]
    Q[User question] --> F[Question embedding and top 3 search]
    E --> F
    F --> G[Retrieved passages and source names]
    G --> H[Gemini prompt restricted to passages]
    H --> I[Answer shown in CLI]
    G --> J[JSONL interaction log]
    H --> J
```

## Project structure

```text
task4_rag_assistant/
├── documents/                 # Self-created sample maintenance references
├── logs/                      # Runtime JSONL retrieval log
├── chunking.py
├── config.py
├── document_loader.py
├── embeddings.py
├── llm_handler.py
├── main.py
├── retriever.py
├── vector_store.py
└── requirements.txt
```

## Design notes

- `sentence-transformers/all-MiniLM-L6-v2` generates both document and query vectors locally, so both sides use the same embedding space. ChromaDB persists the vectors and metadata on disk and ranks by cosine distance.
- Chunks target 500 characters with a 75 character overlap. This keeps the sample passages compact and retains some context across boundaries. The supplied documents are short, so many remain single chunks.
- Top 3 retrieved passages are included in the Gemini request. The prompt says to use only the passages and gives a clear insufficient-information response. Prompting reduces unsupported answers but cannot guarantee that a generative model follows the instruction every time; check displayed passages and logs.
- The source documents are self-created demonstration material, not manufacturer instructions. They do not cover every equipment type, site rule, or maintenance question.
- Retrieval distance is shown as a ranking signal, not a calibrated confidence score. There is no minimum-distance cutoff or formal retrieval/answer evaluation in this basic assignment implementation.

## Sample interaction (illustrative)

Question: `What should I check if a conveyor belt vibrates?`

Retrieved sources: `conveyor_maintenance.txt` (belt tension, vibration, roller alignment, and free rotation inspection instructions).

Expected answer: check belt tension and inspect roller alignment and rotation; the assistant should not add a cause or repair procedure absent from the retrieved passage.

The exact wording can vary by model response. The actual retrieved passages and answer are recorded in the JSONL log after a successful LLM response.
