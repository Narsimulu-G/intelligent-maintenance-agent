from llm_handler import answer_question
from logger import log_interaction
from retriever import build_index, retrieve_for_query


def main() -> None:
    count = build_index()
    print(f"Maintenance knowledge base ready ({count} chunks indexed).")
    print("Ask a maintenance question, or type 'exit' to quit.")
    while True:
        question = input("\nQuestion: ").strip()
        if question.lower() in {"exit", "quit"}:
            break
        if not question:
            print("Please enter a question.")
            continue
        try:
            chunks = retrieve_for_query(question)
            answer = answer_question(question, chunks)
            print("\nRetrieved chunks:")
            for number, chunk in enumerate(chunks, start=1):
                print(
                    f"\n{number}. {chunk['source']} (chunk {chunk['chunk_index']}, "
                    f"cosine distance {chunk['distance']:.4f})\n{chunk['text']}"
                )
            print(f"\nAnswer: {answer}")
            log_interaction(question, chunks, answer)
        except Exception as error:
            print(f"Unable to answer this question: {error}")


if __name__ == "__main__":
    main()
