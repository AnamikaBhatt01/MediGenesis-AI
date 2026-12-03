"""
Evidence-grounded biomedical relationship definitions.
"""

RELATIONSHIP_TYPES = {
    "DISEASE_ASSOCIATED_WITH": {
        "description": "An entity is explicitly associated with a disease in the cited evidence."
    },
    "PARTICIPATES_IN": {
        "description": "An entity participates in a biological process."
    },
    "REGULATES": {
        "description": "An entity is reported to regulate another entity."
    },
    "INVOLVED_IN_PATHWAY": {
        "description": "An entity is involved in a biological pathway."
    },
    "POTENTIAL_THERAPEUTIC_TARGET": {
        "description": "An entity is a candidate for therapeutic investigation."
    },
    "TARGETED_BY_DRUG": {
        "description": "A publication reports that a drug targets an entity."
    },
    "SUPPORTED_BY_PUBLICATION": {
        "description": "A relationship is supported by a scientific publication."
    },
    "MENTIONS_CONCEPT": {
        "description": "A publication mentions a biomedical entity."
    },
    "CO_MENTIONED_WITH": {
        "description": "Two entities occur together in the same evidence sentence; this does not establish causation."
    }
}


def create_relationship(
    source: str,
    target: str,
    relationship: str,
    evidence: str = "",
    source_title: str = "",
    doi: str = ""
) -> dict:

    if relationship not in RELATIONSHIP_TYPES:
        raise ValueError(f"Unknown relationship type: {relationship}")

    if not source or not target:
        raise ValueError("Source and target are required.")

    return {
        "source": source,
        "target": target,
        "relationship": relationship,
        "description": RELATIONSHIP_TYPES[relationship]["description"],
        "evidence": evidence,
        "source_title": source_title,
        "doi": doi
    }
