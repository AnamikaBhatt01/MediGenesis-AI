import unittest
from unittest.mock import patch

from app.core.orchestrator import ResearchOrchestrator


class TestResearchWorkflow(unittest.TestCase):

    @patch("app.core.orchestrator.LiteratureAgent.run")
    def test_complete_workflow(self, mock_literature):
        mock_literature.return_value = {
            "query": "Alzheimer's disease",
            "analysis": {"keywords": ["Alzheimer's disease"]},
            "papers": [
                {
                    "title": "Drug Discovery Study",
                    "authors": "Smith J",
                    "year": "2025",
                    "journal": "Research Journal",
                    "abstract": (
                        "This study investigates a potential therapeutic "
                        "target for Alzheimer's disease. Researchers evaluated "
                        "molecular interactions in experimental models."
                    ),
                    "pmid": "12345",
                    "doi": "10.1234/example",
                    "url": "https://example.org/paper",
                    "source": "Europe PMC",
                }
            ],
            "total_papers": 1,
        }

        result = ResearchOrchestrator().run("Alzheimer's disease")

        self.assertEqual(result["literature"]["total_papers"], 1)
        self.assertGreater(result["knowledge_graph"]["node_count"], 0)
        self.assertGreater(result["reasoning"]["evidence_count"], 0)
        self.assertIn("validation", result)


if __name__ == "__main__":
    unittest.main()