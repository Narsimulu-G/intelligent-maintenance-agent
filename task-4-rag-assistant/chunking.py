def chunk_documents(
    documents: list[dict[str, str]], chunk_size: int = 500, overlap: int = 50
) -> list[dict[str, str]]:
    if chunk_size < 1 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Require chunk_size > overlap >= 0.")

    chunks = []
    for document in documents:
        text = document["text"].strip()
        start = 0
        index = 0
        while start < len(text):
            end = min(start + chunk_size, len(text))
            if end < len(text):
                boundary = max(text.rfind("\n", start, end), text.rfind(". ", start, end))
                if boundary > start + chunk_size // 2:
                    end = boundary + (1 if text[boundary] == "\n" else 1)
            content = text[start:end].strip()
            if content:
                chunks.append({
                    "source": document["source"],
                    "chunk_index": index,
                    "text": content,
                })
                index += 1
            if end >= len(text):
                break
            start = max(start + 1, end - overlap)
            next_space = text.find(" ", start, min(start + 20, len(text)))
            if next_space != -1:
                start = next_space + 1
    return chunks
