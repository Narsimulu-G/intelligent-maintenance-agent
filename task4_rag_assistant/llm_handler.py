import os

from google import genai


def answer_question(question: str, chunks: list[dict]) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing. Add it to the root .env file.")
    context = "\n\n".join(
        f"[Source: {chunk['source']}]\n{chunk['text']}" for chunk in chunks
    )
    prompt = f"""You are an industrial maintenance assistant. Answer the question using only the source passages below.
Do not add outside knowledge or infer procedures that are not stated. If the passages do not contain enough information, say: "The maintenance knowledge base does not provide sufficient information to answer this question."

Source passages:
{context}

Question: {question}
Answer:"""
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
    if not response.text:
        raise RuntimeError("The LLM returned an empty response.")
    return response.text.strip()
