"""BM25 ve yogun vektor sonuclarini Reciprocal Rank Fusion (RRF) ile birlestiren modul."""

from __future__ import annotations

from src.bm25_search import BM25Retriever
from src.chunker import Chunk, SearchResult
from src.vector_search import DEFAULT_MODEL, VectorRetriever

DEFAULT_THRESHOLD = 0.8268


def reciprocal_rank_fusion(
    bm25_results: list[SearchResult],
    vector_results: list[SearchResult],
    k: int = 60,
    top_k: int = 5,
    bm25_weight: float = 1.0,
    vector_weight: float = 1.0,
) -> list[SearchResult]:
    """Iki sirali arama sonucunu yalnizca sira bilgisiyle RRF formulu uzerinden birlestirir."""
    if top_k <= 0:
        return []

    scores: dict[str, float] = {}
    chunks_by_id: dict[str, Chunk] = {}

    for res in bm25_results:
        cid = res.chunk.chunk_id
        chunks_by_id[cid] = res.chunk
        scores[cid] = scores.get(cid, 0.0) + bm25_weight / (k + res.rank)

    for res in vector_results:
        cid = res.chunk.chunk_id
        chunks_by_id[cid] = res.chunk
        scores[cid] = scores.get(cid, 0.0) + vector_weight / (k + res.rank)

    ordered = sorted(scores.items(), key=lambda item: item[1], reverse=True)[:top_k]
    return [
        SearchResult(
            chunk=chunks_by_id[cid],
            score=float(score),
            rank=rank,
            source="hybrid",
        )
        for rank, (cid, score) in enumerate(ordered, start=1)
    ]


class HybridRetriever:
    """BM25, yogun vektor ve RRF tabanli hibrit arama modlarini tek arayuzde sunar."""

    def __init__(
        self,
        chunks: list[Chunk],
        model_name: str = DEFAULT_MODEL,
        rrf_k: int = 60,
        bm25_weight: float = 1.0,
        vector_weight: float = 1.0,
        candidate_k: int = 15,
    ) -> None:
        self.chunks = chunks
        self.rrf_k = rrf_k
        self.bm25_weight = bm25_weight
        self.vector_weight = vector_weight
        self.candidate_k = candidate_k
        self.bm25 = BM25Retriever(chunks)
        self.vector = VectorRetriever(chunks, model_name=model_name)

    def search(self, query: str, top_k: int = 5, mode: str = "hybrid") -> list[SearchResult]:
        """Secilen modda (bm25, vector, hybrid) arama yapar."""
        if mode == "bm25":
            return self.bm25.search(query, top_k=top_k)
        if mode == "vector":
            return self.vector.search(query, top_k=top_k)
        if mode == "hybrid":
            pool_k = max(top_k, self.candidate_k)
            bm25_hits = self.bm25.search(query, top_k=pool_k)
            vector_hits = self.vector.search(query, top_k=pool_k)
            return reciprocal_rank_fusion(
                bm25_hits,
                vector_hits,
                k=self.rrf_k,
                top_k=top_k,
                bm25_weight=self.bm25_weight,
                vector_weight=self.vector_weight,
            )
        raise ValueError(f"Gecersiz arama modu: {mode!r}. 'bm25', 'vector' veya 'hybrid' olmali.")

    def check_answerable(
        self,
        query: str,
        threshold: float = DEFAULT_THRESHOLD,
        top_k: int = 5,
    ) -> tuple[bool, list[SearchResult]]:
        """En yuksek ham kosinus benzerligine gore sorunun kapsam ici olup olmadigini kontrol eder."""
        vector_hits = self.vector.search(query, top_k=top_k)
        if not vector_hits or vector_hits[0].score < threshold:
            return False, vector_hits
        return True, vector_hits
