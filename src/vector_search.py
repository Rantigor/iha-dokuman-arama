"""Yogun vektor (E5) ve FAISS IndexFlatIP tabanli anlamsal arama modulu."""

from __future__ import annotations

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

from src.chunker import Chunk, SearchResult

DEFAULT_MODEL = "intfloat/multilingual-e5-small"


class VectorRetriever:
    """Cumle gomme vektorleri uzerinde L2 normalize ic carpim (kosinus) aramasi yapar."""

    def __init__(self, chunks: list[Chunk], model_name: str = DEFAULT_MODEL) -> None:
        if not chunks:
            raise ValueError("VectorRetriever icin en az bir parca gereklidir.")
        self.chunks = chunks
        self.model_name = model_name
        self._is_e5 = "e5" in model_name.lower()
        self._model = SentenceTransformer(model_name)

        texts = [self._format_passage(f"{c.section}\n{c.text}") for c in chunks]
        embeddings = self._model.encode(texts, show_progress_bar=False)
        vectors = np.asarray(embeddings, dtype=np.float32)
        faiss.normalize_L2(vectors)

        self._index = faiss.IndexFlatIP(vectors.shape[1])
        self._index.add(vectors)

    def _format_passage(self, text: str) -> str:
        return f"passage: {text}" if self._is_e5 else text

    def _format_query(self, text: str) -> str:
        return f"query: {text}" if self._is_e5 else text

    def search(self, query: str, top_k: int = 5) -> list[SearchResult]:
        """Sorguya en yakin top_k parcayi kosinus benzerligine gore dondurur."""
        if top_k <= 0 or not query.strip():
            return []

        k = min(top_k, len(self.chunks))
        query_vec = np.asarray(
            self._model.encode([self._format_query(query)], show_progress_bar=False),
            dtype=np.float32,
        )
        faiss.normalize_L2(query_vec)

        scores, indices = self._index.search(query_vec, k)
        results: list[SearchResult] = []
        for rank, (idx, score) in enumerate(zip(indices[0], scores[0]), start=1):
            if idx < 0:
                continue
            results.append(
                SearchResult(
                    chunk=self.chunks[int(idx)],
                    score=float(score),
                    rank=rank,
                    source="vector",
                )
            )
        return results
