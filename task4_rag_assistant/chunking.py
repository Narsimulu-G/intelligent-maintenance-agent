import re


def chunk_text(text: str, size: int = 500, overlap: int = 75) -> list[str]:
    """Split text on word boundaries with a small overlap between chunks."""
    if size <= 0 or overlap < 0 or overlap >= size:
        raise ValueError("Require size > 0 and 0 <= overlap < size")
    words = re.findall(r"\S+", text)
    chunks, start = [], 0
    while start < len(words):
        end = start
        chars = 0
        while end < len(words) and (chars + len(words[end]) + (end > start)) <= size:
            chars += len(words[end]) + (end > start)
            end += 1
        if end == start:
            end += 1
        chunks.append(" ".join(words[start:end]))
        if end >= len(words):
            break
        start = max(start + 1, end - max(1, round(overlap / 5)))
    return chunks
