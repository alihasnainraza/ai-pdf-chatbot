"""Core retrieval engine for the AI PDF Chatbot.

The engine splits a document into overlapping chunks, represents every
chunk as a TF-IDF vector, and answers a question with the most relevant
passages. It uses only the Python standard library, so the project runs
anywhere and is easy to explain in an interview.
"""

from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass

_WORD = re.compile(r"[a-z0-9]+")
_STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "how", "in", "is", "it", "of", "on", "or", "that", "the", "this",
    "to", "was", "what", "when", "where", "which", "who", "why", "with",
}


def tokenize(text: str) -> list[str]:
    """Return lowercase content words from *text*."""
    return [w for w in _WORD.findall(text.lower()) if w not in _STOP_WORDS]


def chunk_text(text: str, chunk_size: int = 120, overlap: int = 30) -> list[str]:
    """Split *text* into overlapping word chunks."""
    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("chunk_size must be positive and greater than overlap")
    words = text.split()
    if not words:
        return []
    step = chunk_size - overlap
    return [" ".join(words[i : i + chunk_size]) for i in range(0, len(words), step)]


@dataclass(frozen=True)
class Answer:
    """One retrieved passage and its relevance score (0-1)."""

    passage: str
    score: float


class PdfChatbot:
    """Answer questions from a document using TF-IDF retrieval."""

    def __init__(self, text: str, chunk_size: int = 120, overlap: int = 30) -> None:
        self.chunks = chunk_text(text, chunk_size=chunk_size, overlap=overlap)
        if not self.chunks:
            raise ValueError("The document contains no readable text.")
        self._vectors = [self._tfidf(chunk) for chunk in self.chunks]

    def _tfidf(self, chunk: str) -> dict[str, float]:
        counts = Counter(tokenize(chunk))
        total = sum(counts.values()) or 1
        document_frequency = Counter()
        for other in self.chunks:
            document_frequency.update(set(tokenize(other)))
        n_docs = len(self.chunks)
        return {
            word: (count / total) * (math.log((1 + n_docs) / (1 + document_frequency[word])) + 1)
            for word, count in counts.items()
        }

    @staticmethod
    def _cosine(a: dict[str, float], b: dict[str, float]) -> float:
        shared = set(a) & set(b)
        if not shared:
            return 0.0
        numerator = sum(a[w] * b[w] for w in shared)
        denominator = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(
            sum(v * v for v in b.values())
        )
        return numerator / denominator if denominator else 0.0

    def ask(self, question: str, top_k: int = 3) -> list[Answer]:
        """Return the *top_k* most relevant passages for *question*."""
        if not question.strip():
            raise ValueError("Please ask a question.")
        query_counts = Counter(tokenize(question))
        query = {word: float(count) for word, count in query_counts.items()}
        scored = [
            Answer(passage=chunk, score=self._cosine(query, vector))
            for chunk, vector in zip(self.chunks, self._vectors)
        ]
        scored.sort(key=lambda answer: answer.score, reverse=True)
        return [answer for answer in scored[:top_k] if answer.score > 0]
