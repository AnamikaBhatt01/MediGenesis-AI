class DrugDiscoveryReasoner:
    """Generate evidence-based drug discovery research insights."""

    def analyze(self, query: str, evidence: list[dict]) -> dict:
        if not query or not query.strip():
            raise ValueError("Enter a research question.")

        findings = []

        for record in evidence:
            sentences = record.get("evidence_sentences", [])

            for sentence in sentences:
                findings.append({
                    "finding": sentence,
                    "source_title": record.get("title", "Unknown"),
                    "year": record.get("year", ""),
                    "source_url": record.get("source_url", ""),
                    "doi": record.get("doi", ""),
                })

        return {
            "research_question": query.strip(),
            "evidence_count": len(findings),
            "findings": findings,
            "conclusion": (
                "These findings summarize retrieved publication evidence. "
                "They do not establish drug effectiveness or clinical safety."
                if findings
                else "No usable abstract evidence was found. "
                     "Try another research question."
            ),
        }