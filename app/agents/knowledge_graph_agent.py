from app.knowledge_graph.builder import KnowledgeGraphBuilder


class KnowledgeGraphAgent:
    """Build a graph connecting research topics to retrieved publications."""

    def __init__(self):
        self.builder = KnowledgeGraphBuilder()

    def run(self, query: str, papers: list[dict]) -> dict:
        if not query or not query.strip():
            raise ValueError("A research topic is required.")

        graph = self.builder.build(query.strip(), papers)

        nodes = [
            {
                "id": node,
                **attributes,
            }
            for node, attributes in graph.nodes(data=True)
        ]

        edges = [
            {
                "source": source,
                "target": target,
                **attributes,
            }
            for source, target, attributes in graph.edges(data=True)
        ]

        return {
            "query": query.strip(),
            "graph": graph,
            "nodes": nodes,
            "edges": edges,
            "node_count": graph.number_of_nodes(),
            "edge_count": graph.number_of_edges(),
        }