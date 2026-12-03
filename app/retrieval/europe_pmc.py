
import time
import requests
from typing import Any

EUROPE_PMC_API = (
    "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
)


def search_literature(query: str, limit: int = 100) -> list[dict[str, Any]]:
    """
    Retrieve real biomedical publications from Europe PMC.
    Fetch full metadata and abstracts wherever available.
    Remove duplicate publications using their identifiers and titles.
    """

    if not query or not query.strip():
        return []

    limit = max(1, min(int(limit), 1000))
    page_size = min(100, limit)

    cursor_mark = "*"
    papers = []
    seen = set()

    while len(papers) < limit:

        params = {
            "query": query.strip(),
            "format": "json",
            "resultType": "core",
            "pageSize": min(page_size, limit - len(papers)),
            "cursorMark": cursor_mark,
        }

        data = None

        # Retry failed API requests up to 3 times
        for attempt in range(3):
            try:
                response = requests.get(
                    EUROPE_PMC_API,
                    params=params,
                    timeout=30
                )

                response.raise_for_status()
                data = response.json()
                break

            except (requests.RequestException, ValueError) as exc:

                if attempt == 2:
                    raise RuntimeError(
                        f"Europe PMC retrieval failed: {exc}"
                    ) from exc

                time.sleep(1 + attempt)

        if not data:
            break

        results = data.get("resultList", {}).get("result", [])

        if not results:
            break

        for item in results:

            title = (item.get("title") or "").strip()

            if not title:
                continue

            pmid = item.get("pmid") or ""
            pmcid = item.get("pmcid") or ""
            doi = item.get("doi") or ""

            # Normalize title for duplicate detection
            normalized_title = " ".join(title.casefold().split())

            identifiers = set()

            if pmid:
                identifiers.add(f"pmid:{pmid}")

            if pmcid:
                identifiers.add(f"pmcid:{pmcid}")

            if doi:
                identifiers.add(f"doi:{doi.casefold()}")

            # Skip duplicate publications
            if normalized_title in seen:
                continue

            if identifiers.intersection(seen):
                continue

            seen.add(normalized_title)
            seen.update(identifiers)

            # Generate original publication URL
            if pmid:
                url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"

            elif pmcid:
                url = f"https://europepmc.org/articles/{pmcid}"

            elif doi:
                url = f"https://doi.org/{doi}"

            else:
                url = "https://europepmc.org/"

            # Extract actual publication metadata
            abstract = (
                item.get("abstractText")
                or item.get("abstract")
                or "Abstract unavailable"
            )

            paper = {
                "title": title,
                "authors": item.get("authorString") or "Not available",
                "year": (
                    item.get("firstPublicationDate") or ""
                )[:4],
                "journal": item.get("journalTitle") or "Not available",
                "abstract": abstract,
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "url": url,
                "source": "Europe PMC",
            }

            papers.append(paper)

            if len(papers) >= limit:
                break

        # Pagination
        next_cursor = data.get("nextCursorMark")

        if not next_cursor or next_cursor == cursor_mark:
            break

        cursor_mark = next_cursor

    return papers
