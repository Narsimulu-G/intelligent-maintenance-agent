import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
EMBEDDING_MODEL = os.getenv("GEMINI_EMBEDDING_MODEL", "gemini-embedding-001")
OUTPUT_DIMENSIONALITY = 768


def _client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing. Add it to the project .env file.")
    return genai.Client(api_key=api_key)


def embed_texts(texts: list[str], task_type: str) -> list[list[float]]:
    if not texts:
        return []
    client = _client()
    vectors = []
    for text in texts:
        response = client.models.embed_content(
            model=EMBEDDING_MODEL,
            contents=text,
            config=types.EmbedContentConfig(
                task_type=task_type,
                output_dimensionality=OUTPUT_DIMENSIONALITY,
            ),
        )
        if not response.embeddings or not response.embeddings[0].values:
            raise ValueError("Gemini returned an empty embedding.")
        vectors.append(list(response.embeddings[0].values))
    return vectors


def embed_documents(texts: list[str]) -> list[list[float]]:
    return embed_texts(texts, "RETRIEVAL_DOCUMENT")


def embed_query(text: str) -> list[float]:
    return embed_texts([text], "RETRIEVAL_QUERY")[0]
