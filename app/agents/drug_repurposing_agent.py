import re
from app.retrieval.europe_pmc import search_literature


class DrugRepurposingAgent:
    """
    Find literature-reported drug and therapeutic-target associations.

    Results are evidence retrieval leads, not validated drug predictions.
    """

    DRUG_PATTERNS = [
        r"\b[A-Z][a-z]+(?:[- ][A-Z]?[a-z]+)?\b",
        r"\b[A-Z]{2,8}-?\d{0,4}\b",
    ]

    EXCLUDED_NAMES = {
        "Alzheimer", "Parkinson", "Disease", "Protein",
        "Amyloid", "Beta", "Tau", "APP", "BACE1",
        "GSK3B", "CHI3L1", "Dopamine", "Noradrenaline",
        "Neuroinflammation", "MRI", "PubMed", "Europe",
        "Methods", "Results", "Conclusion", "Background",
        "Patients", "Treatment", "Control", "Clinical",
        "Research", "Abstract", "Figure", "Table",
    }

    TARGET_ALIASES = {
        "Amyloid Beta": ["amyloid beta", "amyloid-beta", "Aβ"],
        "Tau Protein": ["tau protein", "tau phosphorylation"],
        "BACE1": ["BACE1", "beta-secretase"],
        "APP": ["amyloid precursor protein"],
        "GSK3B": ["GSK3B", "GSK-3B", "glycogen synthase kinase 3 beta"],
        "Neuroinflammation": ["neuroinflammation"],
        "CHI3L1": ["CHI3L1", "YKL-40"],
        "Dopamine": ["dopamine", "dopaminergic"],
        "Noradrenaline": ["noradrenaline", "norepinephrine"],
    }

    def _find_drug_mentions(self, sentence):
        mentions = set()

        # Match common drug-name suffixes to reduce unrelated matches.
        suffix_pattern = (
            r"\b[A-Za-z][A-Za-z0-9-]{2,}"
            r"(?:mab|nib|zumab|tinib|cillin|mycin|"
            r"azole|pril|sartan|statin|done|prazole)\b"
        )

        for match in re.finditer(suffix_pattern, sentence, re.IGNORECASE):
            name = match.group(0).strip()
            if name.casefold() not in {
                item.casefold() for item in self.EXCLUDED_NAMES
            }:
                mentions.add(name)

        # Capture explicitly capitalized compound names.
        for match in re.finditer(
            r"\b[A-Z][a-z]{3,}(?:[- ][A-Z]?[a-z]{3,})?\b",
            sentence,
        ):
            name = match.group(0).strip()
            if name not in self.EXCLUDED_NAMES:
                mentions.add(name)

        return sorted(mentions)

    def _target_in_sentence(self, sentence, target):
        aliases = self.TARGET_ALIASES.get(target, [target])

        return any(
            re.search(re.escape(alias), sentence, re.IGNORECASE)
            for alias in aliases
        )

    def analyze(self, query, potential_targets, limit_per_target=15):
        if not query or not query.strip():
            raise ValueError("Enter a disease or research question.")

        candidates = []
        search_errors = []
        seen = set()

        for target_data in potential_targets:
            target = target_data.get("target", "").strip()

            if not target:
                continue

            aliases = self.TARGET_ALIASES.get(target, [target])
            search_query = (
                f'"{query.strip()}" AND '
                f'({" OR ".join(chr(34) + alias + chr(34) for alias in aliases)})'
            )

            try:
                papers = search_literature(
                    search_query,
                    limit=limit_per_target,
                )
            except RuntimeError as exc:
                search_errors.append({
                    "target": target,
                    "error": str(exc),
                })
                continue

            for paper in papers:
                abstract = paper.get("abstract", "")

                if not abstract or abstract == "Abstract unavailable":
                    continue

                sentences = re.split(
                    r"(?<=[.!?])\s+",
                    abstract.strip(),
                )

                for sentence in sentences:
                    if len(sentence.strip()) < 30:
                        continue

                    if not self._target_in_sentence(sentence, target):
                        continue

                    drug_mentions = self._find_drug_mentions(sentence)

                    for drug in drug_mentions:
                        key = (
                            drug.casefold(),
                            target.casefold(),
                            paper.get("doi") or paper.get("pmid")
                            or paper.get("title", "").casefold(),
                            sentence.casefold(),
                        )

                        if key in seen:
                            continue

                        seen.add(key)

                        candidates.append({
                            "drug": drug,
                            "target": target,
                            "evidence_sentence": sentence.strip(),
                            "source_title": paper.get("title", ""),
                            "year": paper.get("year", ""),
                            "journal": paper.get("journal", ""),
                            "doi": paper.get("doi", ""),
                            "pmid": paper.get("pmid", ""),
                            "source_url": paper.get("url", ""),
                            "evidence_status": (
                                "Co-mentioned in a target-related sentence; "
                                "drug-target interaction requires verification."
                            ),
                        })

        return {
            "research_question": query.strip(),
            "candidate_count": len(candidates),
            "candidates": candidates,
            "search_errors": search_errors,
            "interpretation": (
                "These are literature-derived drug mentions in sentences "
                "that also mention a prioritized target. They are research "
                "leads, not confirmed drug-target interactions, efficacy "
                "claims, or clinical recommendations. Verify the original "
                "publication and experimental evidence before prioritizing."
            ),
        }
