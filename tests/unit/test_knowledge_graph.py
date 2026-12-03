import unittest

from app.knowledge_graph.builder import KnowledgeGraphBuilder


class TestKnowledgeGraphBuilder(unittest.TestCase):

    def test_builds_topic_publication_graph(self):
        builder = KnowledgeGraphBuilder()

        graph = builder.build(
            "Alzheimer's disease",
            [{
                "title": "Drug Discovery Study",
                "pmid": "12345",
                "year": "2025",
                "url": "https://example.org/paper",
            }],
        )

        self.assertEqual(graph.number_of_nodes(), 2)
        self.assertEqual(graph.number_of_edges(), 1)
        self.assertTrue(graph.has_node("Alzheimer's disease"))
        self.assertTrue(graph.has_node("12345"))

    def test_empty_query(self):
        graph = KnowledgeGraphBuilder().build("", [])
        self.assertEqual(graph.number_of_nodes(), 0)


if __name__ == "__main__":
    unittest.main()