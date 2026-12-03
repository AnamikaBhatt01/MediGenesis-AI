import unittest

from app.agents.knowledge_graph_agent import KnowledgeGraphAgent


class TestKnowledgeGraphAgent(unittest.TestCase):

    def test_builds_graph_from_publications(self):
        agent = KnowledgeGraphAgent()

        result = agent.run(
            "Alzheimer's disease",
            [
                {
                    "title": "Drug Discovery Research",
                    "pmid": "12345",
                    "year": "2025",
                    "url": "https://example.org/paper",
                }
            ],
        )

        self.assertEqual(result["node_count"], 2)
        self.assertEqual(result["edge_count"], 1)
        self.assertEqual(result["nodes"][0]["node_type"], "RESEARCH_TOPIC")

    def test_rejects_empty_query(self):
        with self.assertRaises(ValueError):
            KnowledgeGraphAgent().run("", [])


if __name__ == "__main__":
    unittest.main()