"""IHA teknik dokuman arama sistemi icin komut satiri arayuzu."""

from __future__ import annotations

import argparse

from src.chunker import build_corpus
from src.evaluate import compare_modes, format_markdown_report
from src.hybrid_search import DEFAULT_THRESHOLD, HybridRetriever


def main() -> None:
    parser = argparse.ArgumentParser(description="Turkce IHA dokuman hibrit arama araci")
    parser.add_argument("query", nargs="?", help="Aranacak soru veya teknik terim")
    parser.add_argument("--docs-dir", default="data/docs", help="Markdown dokuman dizini")
    parser.add_argument("--questions", default="data/eval_questions.json", help="Degerlendirme JSON dosyasi")
    parser.add_argument("--mode", choices=("bm25", "vector", "hybrid"), default="hybrid", help="Arama modu")
    parser.add_argument("--top-k", type=int, default=5, help="Gosterilecek sonuc sayisi")
    parser.add_argument(
        "--threshold",
        type=float,
        default=None,
        help=f"Kapsam disi reddetme esigi (kosinus; tek sorguda varsayilan: {DEFAULT_THRESHOLD:.4f}, --eval modunda otomatik kalibrasyon)",
    )
    parser.add_argument(
        "--no-threshold",
        action="store_true",
        help="Tek sorgu modunda kapsam disi esik kontrolunu kapat",
    )
    parser.add_argument("--eval", action="store_true", help="Karsilastirmali degerlendirme tablosunu calistir")
    args = parser.parse_args()

    if args.eval:
        results = compare_modes(
            docs_dir=args.docs_dir,
            questions_path=args.questions,
            top_k=args.top_k,
            abstain_threshold=args.threshold,
        )
        print(format_markdown_report(results))
        return

    if not args.query:
        parser.error("Bir arama sorgusu girin veya --eval bayragini kullanin.")

    chunks = build_corpus(args.docs_dir)
    retriever = HybridRetriever(chunks)

    if not args.no_threshold:
        threshold = DEFAULT_THRESHOLD if args.threshold is None else args.threshold
        answerable, vec_hits = retriever.check_answerable(args.query, threshold=threshold, top_k=args.top_k)
        top_score = vec_hits[0].score if vec_hits else 0.0
        if not answerable:
            print(f"Yetersiz kanit: sorgu kapsam disi gorunuyor (kosinus={top_score:.4f} < esik={threshold:.4f}).")
            if vec_hits:
                print(f"En yakin dokuman: {vec_hits[0].chunk.doc_name} ({vec_hits[0].chunk.section})")
            return

    results = retriever.search(args.query, top_k=args.top_k, mode=args.mode)
    print(f"Mod: {args.mode} | Sonuc sayisi: {len(results)}")
    for hit in results:
        snippet = " ".join(hit.chunk.text.split()[:35])
        print(f"[{hit.rank}] {hit.chunk.doc_name} | {hit.chunk.section} | skor={hit.score:.4f}")
        print(f"    {snippet}...")


if __name__ == "__main__":
    main()
