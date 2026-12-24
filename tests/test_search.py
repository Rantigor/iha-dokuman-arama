import pytest

from src.bm25_search import BM25Retriever, tokenize_tr
from src.chunker import Chunk, SearchResult
from src.hybrid_search import DEFAULT_THRESHOLD, HybridRetriever, reciprocal_rank_fusion


def _sample_chunks() -> list[Chunk]:
    return [
        Chunk("a.md::c00", "a.md", "PID Kontrolu", "Oransal integral turev denetleyicisi ve integral windup.", 6),
        Chunk("b.md::c00", "b.md", "Haberlesme", "MAVLink telemetri protokolu ve HEARTBEAT paketleri.", 5),
        Chunk("c.md::c00", "c.md", "Batarya", "LiPo C-degeri ve hucre gerilim cokmesi riski.", 6),
    ]


def test_tokenize_tr_preserves_turkish_case_and_drops_noise():
    tokens = tokenize_tr("İHA Işık, PID/EKF! a b")
    assert "iha" in tokens
    assert "ışık" in tokens
    assert "pıd" in tokens  # I -> ı kurali hem sorgu hem korpus tarafinda tutarli uygulanir
    assert "ekf" in tokens
    assert "a" not in tokens
    assert "b" not in tokens


def test_bm25_retriever_ranks_exact_term_first():
    retriever = BM25Retriever(_sample_chunks())
    hits = retriever.search("MAVLink HEARTBEAT nedir?", top_k=2)

    assert len(hits) == 2
    assert hits[0].chunk.doc_name == "b.md"
    assert hits[0].source == "bm25"
    assert hits[0].rank == 1
    assert hits[0].score >= hits[1].score


def test_reciprocal_rank_fusion_combines_ranks():
    chunks = _sample_chunks()
    bm25_res = [
        SearchResult(chunks[0], 3.0, 1, "bm25"),
        SearchResult(chunks[1], 1.5, 2, "bm25"),
    ]
    vec_res = [
        SearchResult(chunks[1], 0.88, 1, "vector"),
        SearchResult(chunks[2], 0.80, 2, "vector"),
    ]

    fused = reciprocal_rank_fusion(bm25_res, vec_res, k=60, top_k=3)
    assert [r.chunk.chunk_id for r in fused] == ["b.md::c00", "a.md::c00", "c.md::c00"]
    assert all(r.source == "hybrid" for r in fused)
    expected_b = 1.0 / 62 + 1.0 / 61
    assert fused[0].score == pytest.approx(expected_b)


def test_hybrid_invalid_mode_raises():
    retriever = HybridRetriever.__new__(HybridRetriever)
    with pytest.raises(ValueError, match="Gecersiz arama modu"):
        retriever.search("test", mode="gecersiz")


def test_default_threshold_and_check_answerable():
    assert DEFAULT_THRESHOLD == pytest.approx(0.8268)

    chunk = _sample_chunks()[0]

    class _FakeVector:
        def __init__(self, score: float) -> None:
            self.score = score

        def search(self, query: str, top_k: int = 5) -> list[SearchResult]:
            return [SearchResult(chunk, self.score, 1, "vector")]

    retriever = HybridRetriever.__new__(HybridRetriever)

    retriever.vector = _FakeVector(0.8200)
    answerable, hits = retriever.check_answerable("kapsam disi")
    assert answerable is False
    assert hits[0].score == pytest.approx(0.8200)

    retriever.vector = _FakeVector(0.8300)
    answerable, hits = retriever.check_answerable("kapsam ici")
    assert answerable is True
    assert hits[0].score == pytest.approx(0.8300)
