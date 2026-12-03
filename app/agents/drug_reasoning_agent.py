
import re

from app.reasoning.target_prioritizer import TargetPrioritizer


class DrugReasoningAgent:
    """Identify and prioritize literature-supported biological targets."""

    TARGET_PATTERNS = {
        "Amyloid Beta": [
            r"amyloid[\s-]*beta",
            r"Aβ",
        ],
        "Tau Protein": [
            r"\btau protein\b",
            r"\btau phosphorylation\b",
            r"\bphosphorylated tau\b",
        ],
        "BACE1": [
            r"\bBACE1\b",
            r"\bbeta-secretase\b",
        ],
        "APP": [
            r"\bamyloid precursor protein\b",
            r"\bAPP\b",
        ],
        "GSK3B": [
            r"\bGSK-?3B\b",
            r"\bglycogen synthase kinase 3 beta\b",
        ],
        "Neuroinflammation": [
            r"\bneuroinflammation\b",
            r"\binflammatory response\b",
        ],
        "CHI3L1": [
            r"\bCHI3L1\b",
            r"\bYKL-40\b",
        ],
        "Dopamine": [
            r"\bdopamine\b",
            r"\bdopaminergic\b",
        ],
        "Noradrenaline": [
            r"\bnoradrenaline\b",
            r"\bnorepinephrine\b",
        ],
    }

    def __init__(self):
        self.prioritizer = TargetPrioritizer()

    def analyze(self, query: str, evidence: list[dict]) -> dict:

        if not query or not query.strip():
            raise ValueError("Enter a disease or research question.")

        targets = {}

        for record in evidence:

            text = " ".join([
                record.get("title", ""),
                record.get("abstract", ""),
            ])

            for target, patterns in self.TARGET_PATTERNS.items():

                if any(
                    re.search(pattern, text, re.IGNORECASE)
                    for pattern in patterns
                ):

                    if target not in targets:
                        targets[target] = []

                    matched_sentences = [
                        sentence
                        for sentence in record.get(
                            "evidence_sentences", []
                        )
                        if any(
                            re.search(pattern, sentence, re.IGNORECASE)
                            for pattern in patterns
                        )
                    ]

                    targets[target].append({
                        "source_title": record.get("title", "Unknown"),
                        "year": record.get("year", ""),
                        "doi": record.get("doi", ""),
                        "pmid": record.get("pmid", ""),
                        "source_url": record.get("source_url", ""),
                        "evidence": matched_sentences,
                    })

        target_results = []

        for target, sources in targets.items():
            target_results.append({
                "target": target,
                "sources": sources,
            })

        ranked_targets = self.prioritizer.prioritize(target_results)

        return {
            "research_question": query.strip(),
            "potential_targets": ranked_targets,
            "target_count": len(ranked_targets),
            "prioritization_method": (
                "Literature-support score based on unique supporting "
                "publications and matched evidence sentences."
            ),
            "interpretation": (
                "Priority scores indicate retrieved literature support "
                "only. They do not establish biological causality, "
                "drug binding, drug efficacy, or clinical safety."
            ),
        }
