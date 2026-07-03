import ollama

EMBEDDING_MODEL = "nomic-embed-text"

def get_embedding(text: str) -> list[float]:
    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=text,
    )

    embeddings = response["embeddings"]

    if not embeddings:
        raise RuntimeError("Ollama no devolvio embeddings.")

    return embeddings[0]


class Embeder:
    def embed(self, text: str) -> list[float]:
        return get_embedding(text)
