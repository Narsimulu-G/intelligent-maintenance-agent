import json
from datetime import datetime, timezone
from pathlib import Path

LOG_PATH = Path(__file__).parent / "logs" / "retrieval_logs.json"


def log_interaction(question: str, chunks: list[dict], answer: str) -> None:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    records = []
    if LOG_PATH.exists():
        try:
            records = json.loads(LOG_PATH.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            records = []
    records.append({
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "user_query": question,
        "retrieved_chunks": chunks,
        "generated_response": answer,
    })
    LOG_PATH.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
