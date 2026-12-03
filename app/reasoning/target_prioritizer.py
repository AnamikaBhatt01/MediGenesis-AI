
from collections import defaultdict


class TargetPrioritizer:
    """Rank candidate biological targets using publication evidence."""

    def prioritize(self, target_results: list[dict]) -> list[dict]:
        ranked_targets = []

        for item in target_results:
            sources = item.get("sources", [])

            # Count unique supporting publications.
            unique_sources = {
                source.get("doi") or source.get("source_title")
                for source in sources
                if source.get("doi") or source.get("source_title")
            }

            publication_count = len(unique_sources)
            evidence_count = sum(
                len(source.get("evidence", []))
                for source in sources
            )

            # Transparent literature-support score, not a
            # biological efficacy or drug-binding prediction.
            score = min(
                100,
                publication_count * 15 + evidence_count * 5
            )

            ranked_targets.append({
                "target": item.get("target", "Unknown"),
                "publication_count": publication_count,
                "evidence_count": evidence_count,
                "priority_score": score,
                "priority_level": (
                    "High" if score >= 60
                    else "Moderate" if score >= 30
                    else "Exploratory"
                ),
                "sources": sources,
                "score_interpretation": (
                    "Based on the amount of retrieved literature "
                    "supporting this candidate. Not a measure of "
                    "drug efficacy or clinical validity."
                ),
            })

        return sorted(
            ranked_targets,
            key=lambda item: item["priority_score"],
            reverse=True,
        )
