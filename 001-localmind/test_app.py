import unittest
from app import rank, tokens

class SearchTests(unittest.TestCase):
    def test_rank(self):
        self.assertEqual(rank("python", [("a", "Python code"), ("b", "garden")])[0][1], "a")
    def test_empty(self):
        self.assertEqual(rank("missing", [("a", "hello")]), [])
    def test_unicode(self):
        self.assertEqual(tokens("سلام Python"), ["سلام", "python"])

if __name__ == "__main__":
    unittest.main()
