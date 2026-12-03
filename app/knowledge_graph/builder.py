import re
import networkx as nx

from app.knowledge_graph.relationships import create_relationship


class KnowledgeGraphBuilder:
    """
    Build an evidence-grounded biomedical graph from retrieved papers.
    Co-mentions are not treated as causal or therapeutic relationships.
    """

    BIOMEDICAL_ENTITIES = {
                "Alzheimer's Disease": {
            "type": "DISEASE",
            "patterns": [
                r"\balzheimer'?s?\s+disease\b",
                r"\balzheimer'?s\b"
            ]
        },
"Parkinson's Disease": {
            "type": "DISEASE",
            "patterns": [r"\bparkinson'?s disease\b"]
        },
        "Amyloid Beta": {
            "type": "PROTEIN",
            "patterns": [
                r"\bamyloid[\s-]*beta\b",
                r"A?",
                r"\babeta\b"
            ]
        },
        "Tau Protein": {
            "type": "PROTEIN",
            "patterns": [
                r"\btau protein\b",
                r"\btau pathology\b",
                r"\btau phosphorylation\b"
            ]
        },
        "APP": {
            "type": "GENE",
            "patterns": [r"\bAPP gene\b", r"\bAPP\b"]
        },
        "BACE1": {
            "type": "GENE",
            "patterns": [r"\bBACE1\b", r"\bbeta-secretase 1\b"]
        },
        "GSK3B": {
            "type": "GENE",
            "patterns": [r"GSK3B", r"GSK-3beta"]
        },
        "CHI3L1": {
            "type": "GENE",
            "patterns": [r"\bCHI3L1\b", r"\bYKL-40\b"]
        },
        "Neuroinflammation": {
            "type": "BIOLOGICAL_PROCESS",
            "patterns": [r"\bneuroinflammation\b", r"\binflammation\b"]
        },
        "Endosomal Dysfunction": {
            "type": "BIOLOGICAL_PROCESS",
            "patterns": [
                r"\bendosomal dysfunction\b",
                r"\bendosomal pH\b",
                r"\bendosome\b"
            ]
        },
        "Neurodegeneration": {
            "type": "BIOLOGICAL_PROCESS",
            "patterns": [r"\bneurodegeneration\b", r"\bneurodegenerative\b"]
        },
        "Dopamine": {
            "type": "MOLECULE",
            "patterns": [r"\bdopamine\b", r"\bdopaminergic\b"]
        },
        "Noradrenaline": {
            "type": "MOLECULE",
            "patterns": [r"\bnoradrenaline\b", r"\bnoradrenergic\b"]
        },
        "Brain Networks": {
            "type": "BIOLOGICAL_PROCESS",
            "patterns": [r"\bbrain networks?\b", r"\bstructural brain networks?\b"]
        },
        "Cognition": {
            "type": "BIOLOGICAL_PROCESS",
            "patterns": [r"\bcognition\b", r"\bcognitive\b"]
        },
        "MRI": {
            "type": "TECHNOLOGY",
            "patterns": [r"\bMRI\b", r"\bmagnetic resonance imaging\b"]
        },
        "Oligomerization": {
            "type": "BIOLOGICAL_PROCESS",
            "patterns": [r"\boligomerization\b", r"\boligomerisation\b", r"\boligomers?\b"]
        },
        "Phenotypic Plasticity": {
            "type": "BIOLOGICAL_PROCESS",
            "patterns": [r"\bphenotypic plasticity\b"]
        },
        "Network Control": {
            "type": "BIOLOGICAL_PROCESS",
            "patterns": [r"\bnetwork control\b", r"\bcontrol energy\b"]
        }
    }

    def extract_entities(self, text: str) -> list[str]:
        if not text:
            return []

        found = []
        for name, details in self.BIOMEDICAL_ENTITIES.items():
            if any(
                re.search(pattern, text, re.IGNORECASE)
                for pattern in details["patterns"]
            ):
                found.append(name)
        return found

    # Backward compatibility with the previous builder interface.
    def extract_concepts(self, text: str) -> list[str]:
        return self.extract_entities(text)

    def find_concept_evidence(self, concept: str, text: str) -> str:
        details = self.BIOMEDICAL_ENTITIES.get(concept, {})
        patterns = details.get("patterns", [])
        for sentence in re.split(r"(?<=[.!?])\s+", text or ""):
            if any(re.search(p, sentence, re.IGNORECASE) for p in patterns):
                return sentence.strip()
        return ""

    def add_relationship(
        self,
        graph: nx.Graph,
        source: str,
        target: str,
        relationship: str,
        evidence: str = "",
        source_title: str = "",
        doi: str = "",
    ):
        if source == target:
            return

        relation = create_relationship(
            source=source,
            target=target,
            relationship=relationship,
            evidence=evidence,
            source_title=source_title,
            doi=doi,
        )

        evidence_record = {
            "evidence": relation["evidence"],
            "source_title": relation["source_title"],
            "doi": relation["doi"],
            "relationship": relation["relationship"],
        }

        if graph.has_edge(source, target):
            edge_data = graph[source][target]

            records = edge_data.setdefault("evidence_records", [])
            if evidence_record not in records:
                records.append(evidence_record)

            relation_types = edge_data.setdefault("relationship_types", [])
            if relationship not in relation_types:
                relation_types.append(relationship)

            # Preserve the first relationship as the primary display label.
            edge_data["evidence_count"] = len(records)

        else:
            graph.add_edge(
                relation["source"],
                relation["target"],
                relationship=relation["relationship"],
                relationship_types=[relation["relationship"]],
                description=relation["description"],
                evidence=relation["evidence"],
                source_title=relation["source_title"],
                doi=relation["doi"],
                evidence_records=[evidence_record],
                evidence_count=1,
            )

    def build(self, query: str, papers: list[dict]) -> nx.Graph:
        graph = nx.Graph()
        topic = (query or "").strip()

        if not topic:
            return graph

        graph.add_node(topic, node_type="RESEARCH_TOPIC")

        for index, paper in enumerate(papers or []):
            title = (paper.get("title") or "").strip()
            if not title:
                continue

            paper_id = (
                paper.get("pmid")
                or paper.get("pmcid")
                or paper.get("doi")
                or f"paper_{index}"
            )

            abstract = paper.get("abstract") or ""
            doi = paper.get("doi", "") or ""
            publication_text = f"{title}. {abstract}"

            graph.add_node(
                paper_id,
                node_type="PUBLICATION",
                title=title,
                year=paper.get("year", ""),
                journal=paper.get("journal", ""),
                doi=doi,
                url=paper.get("url", ""),
                source=paper.get("source", "Europe PMC"),
            )

            self.add_relationship(
                graph, topic, paper_id, "SUPPORTED_BY_PUBLICATION",
                evidence=title, source_title=title, doi=doi
            )

            entities = self.extract_entities(publication_text)

            for entity in entities:
                details = self.BIOMEDICAL_ENTITIES[entity]
                graph.add_node(
                    entity,
                    node_type=details["type"],
                    entity_type=details["type"]
                )

                evidence = self.find_concept_evidence(entity, publication_text)

                self.add_relationship(
                    graph, paper_id, entity, "MENTIONS_CONCEPT",
                    evidence=evidence, source_title=title, doi=doi
                )

            # Connect entities only when they appear in the SAME sentence.
            sentences = re.split(r"(?<=[.!?])\s+", publication_text)

            for sentence in sentences:
                sentence_entities = self.extract_entities(sentence)

                if len(sentence_entities) < 2:
                    continue

                for i, first in enumerate(sentence_entities):
                    for second in sentence_entities[i + 1:]:
                        self.add_relationship(
                            graph,
                            first,
                            second,
                            "CO_MENTIONED_WITH",
                            evidence=sentence.strip(),
                            source_title=title,
                            doi=doi
                        )

                # Disease association is added only when both disease and
                # another entity occur in the same evidence sentence.
                diseases = [
                    name for name in sentence_entities
                    if self.BIOMEDICAL_ENTITIES[name]["type"] == "DISEASE"
                ]

                for disease in diseases:
                    for entity in sentence_entities:
                        if entity != disease:
                            self.add_relationship(
                                graph,
                                entity,
                                disease,
                                "DISEASE_ASSOCIATED_WITH",
                                evidence=sentence.strip(),
                                source_title=title,
                                doi=doi
                            )

        return graph
