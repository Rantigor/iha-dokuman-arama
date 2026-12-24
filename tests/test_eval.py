from src.chunker import Chunk, SearchResult
from src.evaluate import compute_metrics, format_markdown_report
from src.hybrid_search import DEFAULT_THRESHOLD


class _FakeRetriever:
    def __init__(self) -> None:
        self._c_a = Chunk("a.md::c00", "a.md", "A", "PID", 1)
        self._c_b = Chunk("b.md::c00", "b.md", "B", "Rota", 1)

    def search(self, query: str, top_k: int = 5, mode: str = "hybrid") -> list[SearchResult]:
        if "PID" in query:
            return [SearchResult(self._c_a, 0.9, 1, mode), SearchResult(self._c_b, 0.7, 2, mode)]
        return [SearchResult(self._c_b, 0.85, 1, mode), SearchResult(self._c_a, 0.75, 2, mode)]

    def check_answerable(self, query: str, threshold: float = DEFAULT_THRESHOLD, top_k: int = 5):
        if "yemek" in query:
            hits = [SearchResult(self._c_b, 0.72, 1, "vector")]
            return 0.72 >= threshold, hits
        hits = [SearchResult(self._c_a, 0.86, 1, "vector")]
        return 0.86 >= threshold, hits


def test_compute_metrics_and_report():
    questions = [
        {"id": "q1", "question": "PID nedir?", "category": "terim", "answerable": True, "expected_doc": "a.md"},
        {"id": "q2", "question": "Ucusu planla", "category": "anlamsal", "answerable": True, "expected_doc": "a.md"},
        {"id": "q3", "question": "yemek tarifi", "category": "kapsam_disi", "answerable": False, "expected_doc": None},
    ]

    metrics = compute_metrics(_FakeRetriever(), questions, top_k=5, mode="hybrid", abstain_threshold=0.80)

    assert metrics["hit@1"] == 0.5
    assert metrics["hit@3"] == 1.0
    assert metrics["hit@5"] == 1.0
    assert metrics["mrr"] == 0.75
    assert metrics["abstention_rate"] == 1.0
    assert metrics["false_abstention_rate"] == 0.0

    report = format_markdown_report({"hybrid": metrics})
    assert "| hybrid |" in report
    assert "0.750" in report
