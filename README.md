# OpsFlo AI Developer Intern Assignment

This repository contains the two selected tasks required by the assessment: Task 1 from Group 1 and Task 4 from Group 2. Each task has its own folder, README, requirements, and entry points.

## Tasks

- [Task 1 — Intelligent Maintenance Agent](<task-1-maintenance-agent/README.md>) classifies complaints, assigns priority, validates the result, and stores it in SQLite. It includes a CLI and Streamlit interface.
- [Task 4 — Retrieval-Based AI Assistant](<task-4-rag-assistant/README.md>) loads maintenance documents, chunks and embeds them, retrieves relevant content from ChromaDB, and generates a grounded answer. It includes a CLI and Streamlit interface.

## Task workflows

### Task 1 — Complaint classification

```mermaid
flowchart LR
    A[Employee complaint] --> B[Gemini classifies issue and priority]
    B --> C[Validate category and priority]
    C --> D[(SQLite complaint database)]
    D --> E[Show saved complaint]
```

### Task 4 — Retrieval-based answers

```mermaid
flowchart LR
    A[Maintenance documents] --> B[Load and split into chunks]
    B --> C[Create Gemini embeddings]
    C --> D[(Chroma vector database)]
    E[User question] --> F[Create query embedding]
    F --> G[Find the most similar chunks]
    D --> G
    G --> H[Gemini answers from retrieved text]
    G --> I[Display and log retrieved chunks]
    H --> I
```

## Setup

Use Python 3.10 or newer. From the repository root in the VS Code terminal:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create `.env` in the repository root with:

```text
GEMINI_API_KEY=your_gemini_api_key
```

## Run the applications

Task 1 Streamlit interface:

```powershell
python -m streamlit run "task-1-maintenance-agent/app.py" --server.port 8501
```

Task 4 Streamlit interface:

```powershell
python -m streamlit run "task-4-rag-assistant/streamlit_app.py" --server.port 8502
```

Both interfaces can run at the same time in separate terminals. Task 1 CLI:

```powershell
python "task-1-maintenance-agent/main.py"
```

Task 4 CLI:

```powershell
python "task-4-rag-assistant/main.py"
```

## Samples and documentation

- [Task 1 sample output](<task-1-maintenance-agent/outputs/sample_output.json>)
- [Task 4 sample output](<task-4-rag-assistant/sample_output.json>)
- [Assumptions](documentation/assumptions.md)
- [Trade-offs](documentation/tradeoffs.md)
- [Production improvements](documentation/production_improvements.md)
- [Architecture](documentation/architecture.md)

The root `requirements.txt` installs both tasks' dependencies. Each task also has a separate requirements file.
