
# OpsFlo AI Developer Intern Assignment

This repository contains the two selected assignment tasks, one from each required group.

| Assignment task | Implementation | Entry point |
|---|---|---|
| Task 1 — Intelligent Maintenance Agent | Root directory: complaint classification, priority assignment, and SQLite storage | `python main.py` or `streamlit run app.py` |
| Task 4 — Retrieval-Based AI Assistant (RAG Basics) | [`task4_rag_assistant/`](task4_rag_assistant/README.md): maintenance document retrieval and grounded answers | `python -m task4_rag_assistant.main` |

See the Task 4 README for its setup, ingestion, usage, architecture, and examples. The Task 1 documentation follows below.

---

# Task 1 — Intelligent Maintenance Agent

## 1. Project Overview

The Intelligent Maintenance Agent is an AI-powered application
that processes industrial equipment maintenance complaints.

Employees can submit maintenance complaints in natural language.
The application uses Google Gemini to classify complaints,
assign maintenance priorities, validate the results, and store
them in an SQLite database.

## 2. Problem Statement

Industrial maintenance teams receive complaints in natural
language. Manually analyzing and prioritizing these complaints
can take time and lead to inconsistent decisions.

This project automates the initial complaint classification
and priority assignment process.

## 3. Project Objectives

- Accept natural-language maintenance complaints.
- Classify complaints into predefined categories.
- Assign maintenance priority.
- Generate structured JSON output.
- Validate AI-generated results.
- Store complaints in an SQLite database.
- Retrieve and display saved complaint records.

## 4. Technologies Used

- Python
- Google Gemini API
- Google GenAI Python SDK
- SQLite
- JSON
- python-dotenv

## 5. Complaint Categories

The application supports four categories:

| Category | Description |
|---|---|
| Electrical | Electrical wiring, power, and electrical faults |
| Mechanical | Motors, belts, bearings, and mechanical faults |
| Sensor | Sensors and measurement-related faults |
| Unknown | Complaints whose category cannot be determined |

## 6. Priority Levels

| Priority | Description |
|---|---|
| High | Equipment stopped, serious overheating, or electrical hazards |
| Medium | Significant faults affecting equipment operation |
| Low | Minor issues that do not seriously affect operation |

## 7. Project Structure

intelligent-maintenance-agent/
- main.py
- classifier.py
- database.py
- prompt.py
- models.py
- requirements.txt
- .env
- .gitignore
- database/
  - maintenance.db
- outputs/
  - sample_output.json
- README.md

## 8. Installation and Setup

### Step 1: Clone or download the project

Open the project folder in VS Code.

### Step 2: Create a virtual environment

    python -m venv venv

### Step 3: Activate the environment

Windows PowerShell:

    .\venv\Scripts\Activate.ps1

### Step 4: Install dependencies

    pip install -r requirements.txt

### Step 5: Configure Gemini API key

Create a `.env` file in the project root:

    GEMINI_API_KEY=your_gemini_api_key

Never share or commit your API key.

## 9. Running the Application

Execute:

    python main.py

Enter a maintenance complaint when prompted.

The application classifies the complaint, validates the
classification, stores the result in SQLite, and displays
the saved record.

## 10. Sample Output

    {
        "id": 1,
        "complaint": "The motor is overheating and producing a burning smell.",
        "category": "Electrical",
        "priority": "High",
        "created_at": "2026-12-24 12:30:00"
    }

## 11. Database Design

Database: maintenance.db

Table: maintenance_complaints

| Column | Data type |
|---|---|
| id | INTEGER PRIMARY KEY AUTOINCREMENT |
| complaint | TEXT |
| category | TEXT |
| priority | TEXT |
| created_at | DATETIME |

The application uses SQLite to store and retrieve maintenance
complaints.

## 12. Validation

The application validates:

- Required JSON fields.
- Allowed complaint categories.
- Allowed priority levels.
- Correct data types.
- Non-empty complaint text.
- Preservation of the original complaint.

Invalid AI responses are rejected.

## 13. AI-Based Classification vs Rule-Based Classification

This project uses Google Gemini for complaint classification
and priority assignment.

Unlike a simple keyword-based rule system, the AI model can
interpret natural-language complaints and understand context.

However, AI predictions may occasionally be incorrect.
The application validates the returned structure and allowed
values, but this does not guarantee that the classification
itself is factually correct.

## 14. Limitations

- Classification depends on Gemini API availability.
- Internet connectivity is required for AI classification.
- AI predictions may occasionally be inaccurate.
- The current application runs through a terminal.
- Human review is recommended for safety-critical complaints.

## 15. Future Improvements

- Add human approval for high-priority complaints.
- Add maintenance history and reporting.
- Improve classification accuracy through evaluation.
- Add authentication and role-based access.
- Introduce monitoring and production error handling.

## 16. Conclusion

The Intelligent Maintenance Agent demonstrates how
generative AI and SQL databases can be combined to automate
industrial maintenance complaint processing.
