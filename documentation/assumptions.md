# Assumptions

- Task 1 and Task 4 are the selected tasks: one from each assignment group.
- Task 1 remains the complaint classification and SQLite workflow in `task-1-maintenance-agent/`.
- Task 4 uses a small, self-authored knowledge base. Its contents are demonstration guidance, not a replacement for approved site procedures or qualified personnel.
- Retrieved maintenance documents are the only answer source for Task 4. If they lack evidence, the assistant should say so.
- The local Chroma database can be rebuilt from the tracked text documents; it is generated state and is ignored by Git.
- Both tasks use the same `GEMINI_API_KEY` from the root `.env` file.
