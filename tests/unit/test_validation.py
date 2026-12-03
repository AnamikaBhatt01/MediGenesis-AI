import unittest

from app.agents.evidence_agent import EvidenceAgent


class TestEvidenceAgent(unittest.TestCase):

    def test_extracts_abstract_sentences(self):
        agent = EvidenceAgent()

        papers = [{
            "title": "Drug Discovery Study",
            "year": "2025",
            "abstract": (
                "This study investigates a potential therapeutic target. "
                "The researchers evaluated several molecular interactions."
            ),
            "url": "https://example.org/paper",
            "doi": "10.1234/example",
        }]

        results = agent.run(papers)

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["title"], "Drug Discovery Study")
        self.assertGreater(results[0]["evidence_sentence_count"], 0)

    def test_skips_missing_abstracts(self):
        agent = EvidenceAgent()

        self.assertEqual(
            agent.run([{"title": "Paper", "abstract": "Abstract unavailable"}]),
            [],
        )


if __name__ == "__main__":
    unittest.main()