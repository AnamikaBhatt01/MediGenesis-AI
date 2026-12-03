class ValidationAgent:
    """Validate research findings and their source references."""

    def run(self, findings: list[dict]) -> dict:
        validated = []
        flagged = []

        for finding in findings:
            text = (finding.get("finding") or "").strip()
            source = (finding.get("source_url") or "").strip()
            title = (finding.get("source_title") or "").strip()

            if text and source and title:
                validated.append({
                    **finding,
                    "validation_status": "SOURCE_REFERENCED",
                })
            else:
                flagged.append({
                    **finding,
                    "validation_status": "INCOMPLETE_SOURCE",
                })

        return {
            "validated_findings": validated,
            "flagged_findings": flagged,
            "validated_count": len(validated),
            "flagged_count": len(flagged),
            "warning": (
                "Source references were checked for completeness only. "
                "Scientific claims have not been independently verified."
            ),
        }