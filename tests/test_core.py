import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pdf_chatbot.core import PdfChatbot, chunk_text, tokenize


class TestCore(unittest.TestCase):
    def test_tokenize_removes_stop_words(self):
        self.assertEqual(tokenize("What is AI?"), ["ai"])

    def test_chunk_text_overlaps(self):
        chunks = chunk_text("one two three four five", chunk_size=3, overlap=1)
        self.assertEqual(chunks[0], "one two three")
        self.assertEqual(chunks[1], "three four five")

    def test_ask_returns_relevant_passage(self):
        text = (
            "Photosynthesis is how plants convert sunlight into energy. " * 5
            + "The French Revolution began in 1789 and changed France. " * 5
        )
        bot = PdfChatbot(text, chunk_size=20, overlap=5)
        answers = bot.ask("How do plants use sunlight?")
        self.assertTrue(answers)
        self.assertIn("Photosynthesis", answers[0].passage)


if __name__ == "__main__":
    unittest.main()
