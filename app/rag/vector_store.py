from typing import Any

import numpy as np


class VectorStore:
    """Store text embeddings and retrieve relevant research passages."""

    def __init__(self):
        self.documents: list[dict[str, Any]] = []
        self.embeddings: np.ndarray | None = None

    def add_documents(
        self,
        documents: list[dict[str, Any]],
        embeddings: np.ndarray,
    ) -> None:
        """Add document chunks and their corresponding embeddings."""

        if len(documents) == 0:
            return

        vectors = np.asarray(embeddings, dtype=np.float32)

        if vectors.ndim != 2:
            raise ValueError("Embeddings must be a two-dimensional array.")

        if len(documents) != len(vectors):
            raise ValueError(
                "Each document must have exactly one embedding."
            )

        if vectors.shape[1] == 0:
            raise ValueError("Embedding vectors cannot be empty.")

        if self.embeddings is not None:
            if vectors.shape[1] != self.embeddings.shape[1]:
                raise ValueError(
                    "New embeddings must have the same dimensions as existing embeddings."
                )

            self.embeddings = np.vstack([self.embeddings, vectors])
        else:
            self.embeddings = vectors.copy()

        self.documents.extend(documents)

    def search(
        self,
        query_embedding: np.ndarray,
        top_k: int = 5,
    ) -> list[dict[str, Any]]:
        """Return the top matching passages using cosine similarity."""

        if top_k < 1:
            raise ValueError("top_k must be at least 1.")

        if not self.documents or self.embeddings is None:
            return []

        query_vector = np.asarray(
            query_embedding,
            dtype=np.float32,
        ).reshape(-1)

        if query_vector.shape[0] != self.embeddings.shape[1]:
            raise ValueError(
                "Query embedding dimensions do not match stored embeddings."
            )

        query_norm = np.linalg.norm(query_vector)

        if query_norm == 0:
            raise ValueError("Query embedding cannot be a zero vector.")

        query_vector = query_vector / query_norm

        similarities = self.embeddings @ query_vector
        ranked_indices = np.argsort(similarities)[::-1][:top_k]

        results = []

        for index in ranked_indices:
            result = dict(self.documents[int(index)])
            result["similarity"] = float(similarities[index])
            results.append(result)

        return results

    def clear(self) -> None:
        """Remove all stored documents and embeddings."""

        self.documents.clear()
        self.embeddings = None

    def __len__(self) -> int:
        return len(self.documents)