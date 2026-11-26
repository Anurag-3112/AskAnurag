from uuid import UUID, uuid5

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

from app.config import settings


# Keep this namespace stable. Changing it would change every generated point ID.
VECTOR_NAMESPACE = UUID("b5e60dd5-50aa-4d25-a75f-2a48ed9d7057")


class VectorStore:
    def __init__(self):
        self.client = QdrantClient(
            url=settings.QDRANT_URL,
            api_key=settings.QDRANT_API_KEY or None,
            timeout=60,
        )
        self.collection_name = settings.QDRANT_COLLECTION

    def collection_exists(self) -> bool:
        return self.client.collection_exists(self.collection_name)

    def create_collection(self, vector_size: int) -> None:
        if self.collection_exists():
            return

        print(f"Creating collection '{self.collection_name}'...")
        self.client.create_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
        )

    @staticmethod
    def _generate_point_id(metadata: dict) -> str:
        """Create a stable ID from the document path and chunk location.

        source_path is relative to the knowledge directory, so files with the
        same basename in different folders remain distinct. The fallback keeps
        compatibility with older callers that only provide `source`.
        """
        source_identity = metadata.get("source_path") or metadata.get("source") or "unknown"
        section = metadata.get("section") or ""
        chunk_index = metadata.get("chunk_index", 0)
        page = metadata.get("page", "")
        identity = f"{source_identity}|{section}|{page}|{chunk_index}"
        return str(uuid5(VECTOR_NAMESPACE, identity))

    def add_documents(self, chunks: list[dict], embeddings: list[list[float]], batch_size: int = 100) -> None:
        if len(chunks) != len(embeddings):
            raise ValueError("Chunks and embeddings count mismatch.")
        if not chunks:
            return

        points = []
        for chunk, embedding in zip(chunks, embeddings):
            metadata = chunk["metadata"]
            points.append(
                PointStruct(
                    id=self._generate_point_id(metadata),
                    vector=embedding,
                    payload={"text": chunk["text"], **metadata},
                )
            )

        for i in range(0, len(points), batch_size):
            batch = points[i : i + batch_size]
            self.client.upsert(collection_name=self.collection_name, points=batch)
            print(f"Uploaded batch {i // batch_size + 1} ({len(batch)} vectors).")

        print(f"Uploaded {len(points)} vectors total.")

    def search(self, query_vector: list[float], limit: int = 3):
        results = self.client.query_points(
            collection_name=self.collection_name,
            query=query_vector,
            limit=limit,
            with_payload=True,
        )
        return results.points

    def delete_collection(self) -> None:
        if self.collection_exists():
            self.client.delete_collection(self.collection_name)
            print(f"Deleted collection '{self.collection_name}'.")
