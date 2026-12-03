from typing import Any

from app.rag.document_processor import process_papers
from app.rag.embeddings import EmbeddingService
from app.rag.vector_store import VectorStore


class ResearchRetriever:
    """Retrieve relevant evidence from biomedical publications."""

    def __init__(self, embedding_service: EmbeddingService | None = None):
        self.embedding_service = embedding_service or EmbeddingService()
        self.vector_store = VectorStore()
        self.indexed_paper_ids: set[str] = set()

    def index_papers(self, papers: list[dict[str, Any]]) -> int:
        """Process publications and index their abstract chunks."""

        new_papers = []

        for paper in papers:
            paper_id = (
                paper.get("pmid")
                or paper.get("pmcid")
                or paper.get("doi")
                or paper.get("url")
                or paper.get("title")
            )

            paper_id = str(paper_id or "").strip()

            if not paper_id or paper_id in self.indexed_paper_ids:
                continue

            new_papers.append(paper)
            self.indexed_paper_ids.add(paper_id)

        chunks = process_papers(new_papers)

        if not chunks:
            return 0

        embeddings = self.embedding_service.embed_texts(
            [chunk["text"] for chunk in chunks]
        )

        if len(embeddings) != len(chunks):
            raise RuntimeError(
                "Embedding count does not match the number of text chunks."
            )

        self.vector_store.add_documents(chunks, embeddings)
        return len(chunks)

    def retrieve(
        self,
        question: str,
        top_k: int = 5,
    ) -> list[dict[str, Any]]:
        """Find the most relevant indexed passages for a research question."""

        if not question or not question.strip():
            raise ValueError("Enter a biomedical research question.")

        if top_k < 1:
            raise ValueError("top_k must be at least 1.")

        if len(self.vector_store) == 0:
            return []

        query_embedding = self.embedding_service.embed_query(question)

        return self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k,
        )

    def clear(self) -> None:
        """Clear the index and its tracked publication identifiers."""

        self.vector_store.clear()
        self.indexed_paper_ids.clear()