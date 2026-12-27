import argparse
import json
from datetime import datetime, timezone

from dotenv import load_dotenv

from .config import LOG_FILE
from .llm_handler import answer_question
from .retriever import ingest, retrieve


def log_interaction(question: str, chunks: list[dict], answer: str) -> None:
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "question": question,
        "retrieved_chunks": chunks,
        "answer": answer,
    }
    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(entry, ensure_ascii=False) + "\n")


def main() -> None:
    load_dotenv()
    parser = argparse.ArgumentParser(description="Task 4: maintenance RAG assistant")
    parser.add_argument("command", choices=["ingest", "ask"])
    parser.add_argument("question", nargs="?", help="Question to ask the knowledge base")
    args = parser.parse_args()

    if args.command == "ingest":
        count = ingest()
        print(f"Indexed {count} chunks in the local ChromaDB knowledge base.")
        return
    if not args.question or not args.question.strip():
        parser.error("ask requires a non-empty question")

    chunks = retrieve(args.question.strip())
    print("\nRetrieved chunks:")
    for index, chunk in enumerate(chunks, 1):
        print(f"\n[{index}] {chunk['source']} (cosine distance: {chunk['distance']:.4f})")
        print(chunk["text"])
    answer = answer_question(args.question.strip(), chunks)
    print("\nAnswer:\n" + answer)
    log_interaction(args.question.strip(), chunks, answer)
    print(f"\nInteraction logged to {LOG_FILE.relative_to(LOG_FILE.parent.parent)}")


if __name__ == "__main__":
    main()
