from typing import Any


def process_paper(paper: dict[str, Any], chunk_size: int = 1000, overlap: int = 150) -> list[dict[str, Any]]:
    """Split a publication's abstract into chunks while preserving its source."""

    if not isinstance(paper, dict):
        raise TypeError("Paper must be provided as a dictionary.")

    if chunk_size < 1:
        raise ValueError("chunk_size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be non-negative and smaller than chunk_size.")

    title = (paper.get("title") or "Untitled publication").strip()
    abstract = (paper.get("abstract") or "").strip()

    if not abstract or abstract == "Abstract unavailable":
        return []

    source_url = paper.get("url") or ""
    doi = paper.get("doi") or ""
    pmid = paper.get("pmid") or ""
    year = paper.get("year") or ""
    authors = paper.get("authors") or "Not available"

    chunks = []
    start = 0
    step = chunk_size - overlap

    while start < len(abstract):
        text = abstract[start:start + chunk_size].strip()

        if text:
            chunks.append({
                "chunk_id": len(chunks),
                "text": text,
                "title": title,
                "authors": authors,
                "year": year,
                "source_url": source_url,
                "doi": doi,
                "pmid": pmid,
            })

        start += step

    return chunks


def process_papers(
    papers: list[dict[str, Any]],
    chunk_size: int = 1000,
    overlap: int = 150,
) -> list[dict[str, Any]]:
    """Process multiple publications into source-linked text chunks."""

    all_chunks = []

    for paper in papers:
        all_chunks.extend(
            process_paper(
                paper,
                chunk_size=chunk_size,
                overlap=overlap,
            )
        )

    return all_chunks