from app.agents.literature_agent import LiteratureAgent
from app.agents.evidence_agent import EvidenceAgent
from app.agents.knowledge_graph_agent import KnowledgeGraphAgent
from app.agents.validation_agent import ValidationAgent
from app.agents.drug_reasoning_agent import DrugReasoningAgent
from app.agents.drug_repurposing_agent import DrugRepurposingAgent

from app.reasoning.drug_discovery import DrugDiscoveryReasoner
from app.rag.retriever import ResearchRetriever


class ResearchOrchestrator:
    """Coordinate the complete evidence-grounded drug discovery workflow."""

    def __init__(self):
        self.literature_agent = LiteratureAgent()
        self.evidence_agent = EvidenceAgent()
        self.graph_agent = KnowledgeGraphAgent()
        self.drug_reasoning_agent = DrugReasoningAgent()
        self.drug_repurposing_agent = DrugRepurposingAgent()
        self.reasoner = DrugDiscoveryReasoner()
        self.validator = ValidationAgent()
        self.retriever = ResearchRetriever()

    def run(self, query: str, limit: int = 10) -> dict:

        if not query or not query.strip():
            raise ValueError("Enter a disease or drug discovery research question.")

        query = query.strip()

        # 1. Retrieve scientific publications.
        literature = self.literature_agent.run(query, limit)
        papers = literature["papers"]

        # 2. Extract publication evidence.
        evidence = self.evidence_agent.run(papers)

        # 3. Build biomedical knowledge graph.
        graph = self.graph_agent.run(query, papers)

        # 4. Index literature and retrieve RAG context.
        rag_chunks_indexed = 0
        rag_results = []
        rag_error = None

        try:
            rag_chunks_indexed = self.retriever.index_papers(papers)
            rag_results = self.retriever.retrieve(query, top_k=5)
        except Exception as exc:
            rag_error = str(exc)

        # 5. Extract source-linked research findings.
        reasoning = self.reasoner.analyze(query, evidence)

        # 6. Identify potential therapeutic targets.
        drug_discovery = self.drug_reasoning_agent.analyze(
            query, evidence
        )

        # 7. Retrieve literature-derived drug repurposing leads.
        drug_repurposing = self.drug_repurposing_agent.analyze(
            query,
            drug_discovery["potential_targets"],
        )

        # 8. Validate source reference completeness.
        validation = self.validator.run(reasoning["findings"])

        return {
            "query": query,
            "literature": literature,
            "evidence": evidence,
            "rag": {
                "chunks_indexed": rag_chunks_indexed,
                "results": rag_results,
                "error": rag_error,
            },
            "knowledge_graph": {
                "nodes": graph["nodes"],
                "edges": graph["edges"],
                "node_count": graph["node_count"],
                "edge_count": graph["edge_count"],
            },
            "reasoning": reasoning,
            "drug_discovery": drug_discovery,
            "drug_repurposing": drug_repurposing,
            "validation": validation,
        }