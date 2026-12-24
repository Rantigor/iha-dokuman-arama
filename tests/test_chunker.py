from pathlib import Path

from src.chunker import build_corpus, chunk_markdown, load_markdown_docs


def test_chunk_markdown_splits_headings_and_overlaps():
    long_body = " ".join(f"kelime{i}" for i in range(25))
    text = f"# Ana Baslik\n\nGiris cumlesi.\n\n## Alt Bolum\n\n{long_body}\n"

    chunks = chunk_markdown("ornek.md", text, max_words=12, overlap_words=3)

    assert len(chunks) == 4
    assert chunks[0].chunk_id == "ornek.md::c00"
    assert chunks[0].section == "Ana Baslik"
    assert chunks[1].section == "Alt Bolum"
    assert chunks[1].word_count == 12
    # Ikinci ve ucuncu pencere arasinda 3 kelimelik ortusme olmali
    assert chunks[1].text.split()[-3:] == chunks[2].text.split()[:3]


def test_load_and_build_corpus(tmp_path: Path):
    (tmp_path / "02_b.md").write_text("# B\n\nIkinci dosya icerigi.", encoding="utf-8")
    (tmp_path / "01_a.md").write_text("# A\n\nIlk dosya icerigi.", encoding="utf-8")

    docs = load_markdown_docs(tmp_path)
    assert [name for name, _ in docs] == ["01_a.md", "02_b.md"]

    corpus = build_corpus(tmp_path, max_words=50, overlap_words=10)
    assert len(corpus) == 2
    assert corpus[0].doc_name == "01_a.md"
    assert corpus[1].doc_name == "02_b.md"
