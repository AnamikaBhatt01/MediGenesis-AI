from typing import Any


def extract_entities(papers: list[dict[str, Any]]) -> list[dict[str, str]]:
    """Extract basic research entities from publication metadata."""
    entities = []
    seen = set()

    for paper in papers:
        for entity_type, field in [
            ("DISEASE_OR_TOPIC", "query"),
            ("PUBLICATION", "title"),
        ]:
            value = (paper.get(field) or "").strip()

            if value and (entity_type, value.lower()) not in seen:
                entities.append({
                    "name": value,
                    "type": entity_type,
                })
                seen.add((entity_type, value.lower()))

    return entities