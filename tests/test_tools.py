import unittest

from tools import web_search, document_retrieval


class TestResearchTools(unittest.TestCase):

    def test_web_search(self):
        result = web_search("Artificial Intelligence")
        self.assertIn("content", result)
        self.assertIn("source", result)
        self.assertIn("intelligence", result["content"].lower())

    def test_document_retrieval(self):
        result = document_retrieval("Artificial Intelligence")
        self.assertIn("content", result)
        self.assertIn("source", result)

    def test_generative_ai(self):
        result = web_search("What is Generative AI?")
        self.assertIn("generative", result["content"].lower())

    def test_unknown_topic(self):
        result = web_search("Unknown Topic")
        self.assertIn("No matching", result["content"])

    def test_warehouse_management(self):
        result = document_retrieval("Warehouse Management")
        self.assertIn("inventory", result["content"].lower())

    def test_web_search_error(self):
        with self.assertRaises(ConnectionError):
            web_search("Artificial Intelligence simulate error")


if __name__ == "__main__":
    unittest.main()