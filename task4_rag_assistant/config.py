from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCUMENTS_DIR = ROOT / "documents"
VECTOR_DB_DIR = ROOT / "vector_db"
LOGS_DIR = ROOT / "logs"
LOG_FILE = LOGS_DIR / "retrieval_logs.jsonl"
COLLECTION_NAME = "maintenance_documents"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
TOP_K = 3
CHUNK_SIZE = 500
CHUNK_OVERLAP = 75
