import unittest

from app import Passage, answer_question, retrieve, split_documents


class KnowledgeSplittingTests(unittest.TestCase):
    def test_splits_non_empty_paragraphs(self):
        passages = split_documents("First paragraph.\n\n\nSecond paragraph.")
        self.assertEqual(len(passages), 2)
        self.assertEqual(passages[0].text, "First paragraph.")
        self.assertEqual(passages[1].text, "Second paragraph.")

    def test_keeps_source_label(self):
        passages = split_documents("A useful note.", source="notes.md")
        self.assertEqual(passages[0].source, "notes.md")


class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.passages = [
            Passage("rag.md", "RAG retrieves documents before a language model generates a response."),
            Passage("python.md", "Python is a programming language used for automation."),
            Passage("vector.md", "Cosine similarity compares the direction of two vectors."),
        ]

    def test_retrieves_relevant_passage_first(self):
        results = retrieve("How does retrieval augmented generation work?", self.passages)
        self.assertTrue(results)
        self.assertEqual(results[0].passage.source, "rag.md")

    def test_empty_question_is_rejected(self):
        with self.assertRaises(ValueError):
            retrieve("   ", self.passages)

    def test_empty_collection_returns_no_results(self):
        self.assertEqual(retrieve("anything", []), [])

    def test_answer_includes_source_and_grounding_note(self):
        output = answer_question("What is cosine similarity?", self.passages)
        self.assertIn("vector.md", output)
        self.assertIn("not a generated answer", output)


if __name__ == "__main__":
    unittest.main()
