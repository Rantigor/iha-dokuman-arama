"""Turkce normalizasyon ve BM25Okapi tabanli sozcuksel arama modulu."""

from __future__ import annotations

import re
import numpy as np
from rank_bm25 import BM25Okapi

from src.chunker import Chunk, SearchResult

_TR_LOWER_TABLE = str.maketrans({"İ": "i", "I": "ı"})
_TOKEN_RE = re.compile(r"[^\wçğıöşü]+", re.UNICODE)


def tokenize_tr(text: str) -> list[str]:
    """Turkce karakter kurallarina uygun kucuk harf donusumu ve tokenizasyon yapar."""
    normalized = text.translate(_TR_LOWER_TABLE).lower()
    cleaned = _TOKEN_RE.sub(" ", normalized)
    return [tok for tok in cleaned.split() if len(tok) > 1]


class BM25Retriever:
    """Parca listesi uzerinde BM25Okapi ile sozcuksel arama yapar."""

    def __init__(self, chunks: list[Chunk]) -> None:
        if not chunks:
            raise ValueError("BM25Retriever icin en az bir parca gereklidir.")
        self.chunks = chunks
        tokenized_corpus = [tokenize_tr(f"{c.section} {c.text}") for c in chunks]
        self._bm25 = BM25Okapi(tokenized_corpus)

    def search(self, query: str, top_k: int = 5) -> list[SearchResult]:
        """Sorguyla en uyumlu top_k parcayi azalan BM25 skoruna gore dondurur."""
        if top_k <= 0:
            return []
        query_tokens = tokenize_tr(query)
        if not query_tokens:
            return []

        scores = self._bm25.get_scores(query_tokens)
        order = np.argsort(scores)[::-1][:top_k]

        results: list[SearchResult] = []
        for rank, idx in enumerate(order, start=1):
            chunk = self.chunks[int(idx)]
            results.append(
                SearchResult(
                    chunk=chunk,
                    score=float(scores[int(idx)]),
                    rank=rank,
                    source="bm25",
                )
            )
        return results
