import unittest
from unittest.mock import Mock, patch

from app.retrieval.europe_pmc import search_literature


class TestLiteratureRetrieval(unittest.TestCase):

    def test_empty_query(self):
        self.assertEqual(search_literature(""), [])
        self.assertEqual(search_literature("   "), [])

    @patch("app.retrieval.europe_pmc.requests.get")
    def test_successful_search(self, mock_get):
        mock_response = Mock()
        mock_response.raise_for_status.return_value = None
        mock_response.json.return_value = {
            "resultList": {
                "result": [
                    {
                        "title": "Drug Discovery Research",
                        "authorString": "Smith J",
                        "firstPublicationDate": "2025-03-10",
                        "journalTitle": "Research Journal",
                        "abstractText": "A research abstract.",
                        "pmid": "12345678",
                        "pmcid": "",
                        "doi": "10.1234/example",
                    }
                ]
            }
        }
        mock_get.return_value = mock_response

        papers = search_literature("drug discovery")

        self.assertEqual(len(papers), 1)
        self.assertEqual(papers[0]["title"], "Drug Discovery Research")
        self.assertEqual(papers[0]["year"], "2025")
        self.assertEqual(
            papers[0]["url"],
            "https://pubmed.ncbi.nlm.nih.gov/12345678/",
        )

    @patch("app.retrieval.europe_pmc.requests.get")
    def test_no_results(self, mock_get):
        mock_response = Mock()
        mock_response.raise_for_status.return_value = None
        mock_response.json.return_value = {
            "resultList": {"result": []}
        }
        mock_get.return_value = mock_response

        self.assertEqual(search_literature("unknown topic"), [])

    @patch("app.retrieval.europe_pmc.requests.get")
    def test_api_error(self, mock_get):
        import requests

        mock_get.side_effect = requests.Timeout("Request timed out")

        with self.assertRaises(RuntimeError):
            search_literature("drug discovery")


if __name__ == "__main__":
    unittest.main()