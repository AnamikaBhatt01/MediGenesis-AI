from app.agents.query_agent import QueryAgent
from app.retrieval.europe_pmc import search_literature


class LiteratureAgent:
    """Discover and combine relevant biomedical publications."""

    def __init__(self):
        self.query_agent = QueryAgent()

    def run(self, query: str, limit: int = 10) -> dict:
        if not query or not query.strip():
            raise ValueError("Enter a biomedical research question.")

        limit = max(1, min(int(limit), 100))
        clean_query = query.strip()

        analysis = self.query_agent.analyze_query(clean_query)
        keywords = analysis.get("keywords", [])

        # Search the original question first, then AI-generated keywords.
        search_terms = [clean_query]

        for keyword in keywords:
            keyword = str(keyword).strip()
            if keyword and keyword.lower() not in {
                term.lower() for term in search_terms
            }:
                search_terms.append(keyword)

        papers_by_id = {}
        search_errors = []

        for term in search_terms[:7]:
            remaining = limit - len(papers_by_id)

            if remaining <= 0:
                break

            try:
                results = search_literature(
                    query=term,
                    limit=min(remaining, 15),
                )
            except RuntimeError as exc:
                search_errors.append({
                    "search_term": term,
                    "error": str(exc),
                })
                continue

            for paper in results:
                paper_id = (
                    paper.get("pmid")
                    or paper.get("pmcid")
                    or paper.get("doi")
                    or paper.get("title", "").strip().lower()
                )

                if paper_id:
                    papers_by_id.setdefault(paper_id, paper)

                if len(papers_by_id) >= limit:
                    break

        papers = list(papers_by_id.values())[:limit]

        return {
            "query": clean_query,
            "analysis": analysis,
            "papers": papers,
            "total_papers": len(papers),
            "search_terms": search_terms[:7],
            "search_errors": search_errors,
        }