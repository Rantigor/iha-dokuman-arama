"""BM25, yogun vektor ve hibrit arama modlarini sayisal olarak karsilastiran modul."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import time

from src.bm25_search import BM25Retriever
from src.chunker import build_corpus
from src.hybrid_search import HybridRetriever

MODES = ("bm25", "vector", "hybrid")


def load_eval_questions(path: Path | str) -> list[dict]:
    """Etiketli degerlendirme sorularini JSON dosyasindan yukler."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _calibrate_threshold(scores_ans: list[float], scores_oos: list[float]) -> tuple[float, dict]:
    """Cevaplanabilir ve kapsam disi E5 kosinus skorlarina gore esik kalibre eder."""
    all_scores = sorted({round(s, 4) for s in scores_ans + scores_oos})
    candidates = [round((a + b) / 2.0, 4) for a, b in zip(all_scores, all_scores[1:])] or [0.78]
    best_thr, best_bal = 0.78, -1.0
    for thr in candidates:
        tpr = sum(s < thr for s in scores_oos) / len(scores_oos) if scores_oos else 0.0
        tnr = sum(s >= thr for s in scores_ans) / len(scores_ans) if scores_ans else 0.0
        if (tpr + tnr) / 2.0 > best_bal:
            best_thr, best_bal = thr, (tpr + tnr) / 2.0
    stats = {
        "answerable_min": round(min(scores_ans), 4),
        "answerable_max": round(max(scores_ans), 4),
        "answerable_mean": round(sum(scores_ans) / len(scores_ans), 4),
        "oos_min": round(min(scores_oos), 4),
        "oos_max": round(max(scores_oos), 4),
        "oos_mean": round(sum(scores_oos) / len(scores_oos), 4),
        "balanced_accuracy": round(best_bal, 4),
    }
    return best_thr, stats


def compute_metrics(
    retriever: HybridRetriever,
    questions: list[dict],
    top_k: int = 5,
    mode: str = "hybrid",
    abstain_threshold: float | None = None,
) -> dict:
    """Hit@1, Hit@3, Hit@5, MRR, kategori kirilimi ve abstention metriklerini hesaplar."""
    answerable = [q for q in questions if q.get("answerable", False)]
    out_of_scope = [q for q in questions if not q.get("answerable", False)]
    hit1 = hit3 = hit5 = false_abstain = 0
    mrr_sum = 0.0
    by_cat: dict[str, dict[str, float]] = {}

    for q in answerable:
        docs = [h.chunk.doc_name for h in retriever.search(q["question"], top_k=top_k, mode=mode)]
        rank = docs.index(q["expected_doc"]) + 1 if q["expected_doc"] in docs else None
        cat = by_cat.setdefault(q["category"], {"count": 0, "hit@1": 0, "hit@3": 0, "hit@5": 0, "mrr": 0.0})
        cat["count"] += 1
        if rank is not None:
            for k, flag in ((1, rank <= 1), (3, rank <= 3), (5, rank <= 5)):
                if flag:
                    cat[f"hit@{k}"] += 1
            hit1 += int(rank <= 1)
            hit3 += int(rank <= 3)
            hit5 += int(rank <= 5)
            mrr_sum += 1.0 / rank
            cat["mrr"] += 1.0 / rank
        if abstain_threshold is not None:
            ok, _ = retriever.check_answerable(q["question"], threshold=abstain_threshold, top_k=top_k)
            false_abstain += int(not ok)

    n = len(answerable)
    metrics = {
        "mode": mode,
        "answerable_count": n,
        "oos_count": len(out_of_scope),
        "hit@1": round(hit1 / n, 4) if n else 0.0,
        "hit@3": round(hit3 / n, 4) if n else 0.0,
        "hit@5": round(hit5 / n, 4) if n else 0.0,
        "mrr": round(mrr_sum / n, 4) if n else 0.0,
        "by_category": {
            k: {
                "count": int(v["count"]),
                "hit@1": round(v["hit@1"] / v["count"], 4),
                "hit@3": round(v["hit@3"] / v["count"], 4),
                "hit@5": round(v["hit@5"] / v["count"], 4),
                "mrr": round(v["mrr"] / v["count"], 4),
            }
            for k, v in by_cat.items()
        },
    }
    if abstain_threshold is not None:
        oos_details = []
        for q in out_of_scope:
            ok, hits = retriever.check_answerable(q["question"], threshold=abstain_threshold, top_k=top_k)
            oos_details.append({"id": q["id"], "top_score": round(hits[0].score, 4) if hits else 0.0, "rejected": not ok})
        oos_rejected = sum(d["rejected"] for d in oos_details)
        metrics.update(
            {
                "abstain_threshold": abstain_threshold,
                "abstention_rate": round(oos_rejected / len(out_of_scope), 4) if out_of_scope else 0.0,
                "false_abstention_rate": round(false_abstain / n, 4) if n else 0.0,
                "oos_details": oos_details,
            }
        )
    return metrics


def compare_modes(
    docs_dir: Path | str,
    questions_path: Path | str,
    top_k: int = 5,
    abstain_threshold: float | None = None,
) -> dict[str, dict]:
    """BM25, vektor ve hibrit modlarini ayni korpus ve soru setinde karsilastirir."""
    questions = load_eval_questions(questions_path)
    retriever = HybridRetriever(build_corpus(docs_dir))
    if abstain_threshold is None:
        ans_s = [retriever.vector.search(q["question"], top_k=1)[0].score for q in questions if q["answerable"]]
        oos_s = [retriever.vector.search(q["question"], top_k=1)[0].score for q in questions if not q["answerable"]]
        abstain_threshold, _ = _calibrate_threshold(ans_s, oos_s)
    return {m: compute_metrics(retriever, questions, top_k=top_k, mode=m, abstain_threshold=abstain_threshold) for m in MODES}


def format_markdown_report(results: dict[str, dict]) -> str:
    """Karsilastirma sonuclarini Markdown tablosu olarak bicimlendirir."""
    lines = [
        "# Benchmark Raporu",
        "",
        "| Mod | Hit@1 | Hit@3 | Hit@5 | MRR | Terim Hit@1 | Anlamsal Hit@1 | Karma Hit@1 | Kapsam Disi Red | Yanlis Red |",
        "| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for mode in MODES:
        if mode not in results:
            continue
        r = results[mode]
        c = r["by_category"]
        abs_s = f"{r['abstention_rate']:.2%}" if "abstention_rate" in r else "-"
        fabs_s = f"{r['false_abstention_rate']:.2%}" if "false_abstention_rate" in r else "-"
        lines.append(
            f"| {mode} | {r['hit@1']:.3f} | {r['hit@3']:.3f} | {r['hit@5']:.3f} | {r['mrr']:.3f} "
            f"| {c.get('terim', {}).get('hit@1', 0.0):.3f} | {c.get('anlamsal', {}).get('hit@1', 0.0):.3f} "
            f"| {c.get('karma', {}).get('hit@1', 0.0):.3f} | {abs_s} | {fabs_s} |"
        )
    return "\n".join(lines) + "\n"


def _bm25_chunking_check(docs_dir: Path, questions: list[dict]) -> list[dict]:
    """Farkli parca boyutlarinin BM25 uzerindeki etkisini olcer."""
    ans = [q for q in questions if q.get("answerable", False)]
    rows = []
    for max_w, ov_w in ((100, 20), (160, 30), (240, 40)):
        chunks = build_corpus(docs_dir, max_words=max_w, overlap_words=ov_w)
        bm25 = BM25Retriever(chunks)
        h1 = sum(bm25.search(q["question"], top_k=1)[0].chunk.doc_name == q["expected_doc"] for q in ans)
        mrr = sum(
            1.0 / (docs.index(q["expected_doc"]) + 1)
            for q in ans
            for docs in ([h.chunk.doc_name for h in bm25.search(q["question"], top_k=5)],)
            if q["expected_doc"] in docs
        )
        rows.append({"max_words": max_w, "overlap_words": ov_w, "chunk_count": len(chunks),
                     "bm25_hit@1": round(h1 / len(ans), 4), "bm25_mrr": round(mrr / len(ans), 4)})
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="IHA dokuman arama benchmark araci")
    parser.add_argument("--docs-dir", default="data/docs")
    parser.add_argument("--questions", default="data/eval_questions.json")
    parser.add_argument("--out-dir", default="results")
    parser.add_argument("--top-k", type=int, default=5)
    args = parser.parse_args()

    t0 = time.perf_counter()
    docs_dir, out_dir = Path(args.docs_dir), Path(args.out_dir)
    chunks = build_corpus(docs_dir, max_words=160, overlap_words=30)
    questions = load_eval_questions(args.questions)
    retriever = HybridRetriever(chunks)

    ans_s = [retriever.vector.search(q["question"], top_k=1)[0].score for q in questions if q["answerable"]]
    oos_s = [retriever.vector.search(q["question"], top_k=1)[0].score for q in questions if not q["answerable"]]
    threshold, score_stats = _calibrate_threshold(ans_s, oos_s)
    results = {m: compute_metrics(retriever, questions, top_k=args.top_k, mode=m, abstain_threshold=threshold) for m in MODES}
    chunk_rows = _bm25_chunking_check(docs_dir, questions)
    elapsed = round(time.perf_counter() - t0, 2)

    out_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "model": retriever.vector.model_name,
        "chunk_params": {"max_words": 160, "overlap_words": 30, "chunk_count": len(chunks)},
        "calibrated_threshold": threshold,
        "cosine_score_stats": score_stats,
        "elapsed_seconds": elapsed,
        "modes": results,
        "bm25_chunking_comparison": chunk_rows,
    }
    (out_dir / "benchmark_metrics.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    report = format_markdown_report(results) + (
        f"\n- Model: `{retriever.vector.model_name}`\n"
        f"- Korpus: 12 dokuman, {len(chunks)} parca (`max_words=160`, `overlap_words=30`)\n"
        f"- Kalibre edilen esik (`check_answerable`): `{threshold}`\n"
        f"- Kosinus skorlari (cevaplanabilir): min={score_stats['answerable_min']}, ort={score_stats['answerable_mean']}, maks={score_stats['answerable_max']}\n"
        f"- Kosinus skorlari (kapsam disi): min={score_stats['oos_min']}, ort={score_stats['oos_mean']}, maks={score_stats['oos_max']}\n"
        f"- Sure: {elapsed} sn\n\n## Parca Boyutu Kontrolu (BM25)\n\n"
        "| max_words | overlap | parca sayisi | BM25 Hit@1 | BM25 MRR |\n| :---: | :---: | :---: | :---: | :---: |\n"
    )
    report += "".join(f"| {r['max_words']} | {r['overlap_words']} | {r['chunk_count']} | {r['bm25_hit@1']:.3f} | {r['bm25_mrr']:.3f} |\n" for r in chunk_rows)
    report += "\n## Kapsam Disi Soru Detaylari\n\n| ID | En Yuksek Kosinus | Reddedildi mi |\n| :---: | :---: | :---: |\n"
    report += "".join(f"| {d['id']} | {d['top_score']:.4f} | {'Evet' if d['rejected'] else 'Hayir'} |\n" for d in results["hybrid"]["oos_details"])
    (out_dir / "benchmark_report.md").write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
