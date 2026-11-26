from fastembed import TextEmbedding


class EmbeddingService:

    def __init__(self):
        self.model = TextEmbedding(
            model_name="BAAI/bge-small-en-v1.5"
        )

    def embed_documents(
        self,
        texts: list[str]
    ) -> list[list[float]]:

        embeddings = self.model.embed(texts)

        return [
            embedding.tolist()
            for embedding in embeddings
        ]

    def embed_query(
        self,
        query: str
    ) -> list[float]:

        embedding = list(
            self.model.embed([query])
        )[0]

        return embedding.tolist()