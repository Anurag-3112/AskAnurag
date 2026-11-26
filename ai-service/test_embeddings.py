from app.rag.embeddings import EmbeddingService

embedding_service = EmbeddingService()

texts = [
    "Built ReadyBuy using Redis and RabbitMQ.",
    "Studied Computer Science at VIT Bhopal.",
    "Built a patient appointment platform."
]

vectors = embedding_service.embed_documents(texts)

print(len(vectors))
print(len(vectors[0]))
