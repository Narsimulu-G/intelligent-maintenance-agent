# Production improvements

- Replace the demonstration knowledge base with approved, versioned manuals and procedures, including access controls and document ownership.
- Add document parsing for PDFs, page-level metadata, ingestion validation and a controlled re-index workflow.
- Evaluate retrieval and answer faithfulness on a reviewed question set; tune chunk boundaries, top-k and thresholds from measured results.
- Add citation checks, a confidence or abstention threshold, and human review for safety-critical requests.
- Protect the vector store and logs, define retention policies, and avoid recording sensitive user content unnecessarily.
- Add authentication, monitoring, rate limits, retries and model/provider health reporting.
- Move persistent vector data to a managed service for multi-user deployment and back it up.
- Keep Task 1's SQLite complaint data and Task 4's document knowledge base governed independently, with appropriate access controls and audit trails.
