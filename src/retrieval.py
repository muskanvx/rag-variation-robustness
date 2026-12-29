"""Retrievers: given a question, return the IDs of the most relevant passages."""

import re

import numpy as np
from rank_bm25 import BM25Okapi

TOKEN_PATTERN = re.compile(r"\w+")


def tokenize(text: str) -> list[str]:
    """Lowercase the text and split it into word tokens."""
    return TOKEN_PATTERN.findall(text.lower())


class BM25Retriever:
    """Lexical retriever: scores passages by weighted word overlap with the query."""

    def __init__(self, corpus: list[dict[str, str]]) -> None:
        self.pids = [p["pid"] for p in corpus]
        tokenized_corpus = [tokenize(p["text"]) for p in corpus]
        self.bm25 = BM25Okapi(tokenized_corpus)  # builds word statistics once

    def search(self, query: str, k: int = 10) -> list[str]:
        """Return the IDs of the k highest-scoring passages, best first."""
        scores = self.bm25.get_scores(tokenize(query))  # one score per passage
        top_indices = np.argsort(scores)[::-1][:k]       # sort high→low, keep k
        return [self.pids[i] for i in top_indices]
    