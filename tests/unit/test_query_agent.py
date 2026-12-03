import unittest
from unittest.mock import patch

from app.agents.query_agent import QueryAgent


class TestQueryAgent(unittest.TestCase):

    def test_empty_query(self):
        agent = QueryAgent()

        with self.assertRaises(ValueError):
            agent.analyze_query("")

    @patch.dict("os.environ", {}, clear=True)
    def test_without_api_key(self):
        agent = QueryAgent()
        result = agent.analyze_query("Alzheimer's disease")

        self.assertEqual(result["disease"], "Alzheimer's disease")
        self.assertIn("keywords", result)


if __name__ == "__main__":
    unittest.main()