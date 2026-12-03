
import re
from typing import Any


class EvidenceAgent:
    """Extract traceable evidence from scientific publication abstracts."""

    def run(self, papers: list[dict]) -> list[dict[str, Any]]:

        evidence_records = []

        for paper in papers:

            abstract = paper.get("abstract", "")

            if not abstract or abstract == "Abstract unavailable":
                continue

            # Split abstract into individual sentences.
            sentences = re.split(
                r"(?<=[.!?])\s+",
                abstract.strip()
            )

            sentences = [
                sentence.strip()
                for sentence in sentences
                if len(sentence.strip()) > 30
            ]

            if not sentences:
                continue

            evidence_records.append({

                # Publication identification
                "title": paper.get("title", "Untitled"),
                "year": paper.get("year", ""),
                "journal": paper.get("journal", ""),
                "authors": paper.get("authors", ""),

                # Source identification
                "pmid": paper.get("pmid", ""),
                "pmcid": paper.get("pmcid", ""),
                "doi": paper.get("doi", ""),
                "source_url": paper.get("url", ""),
                "source": paper.get("source", "Europe PMC"),

                # Original publication content
                "abstract": abstract,

                # Extracted evidence
                "evidence_sentences": sentences,
                "evidence_sentence_count": len(sentences),

                # Evidence traceability
                "evidence_source": "Publication abstract",
            })

        return evidence_records
