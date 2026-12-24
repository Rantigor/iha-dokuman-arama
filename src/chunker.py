"""Markdown dokumanlarini baslik bazli ve ortusmeli parcalara bolen modul."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    doc_name: str
    section: str
    text: str
    word_count: int


@dataclass(frozen=True)
class SearchResult:
    chunk: Chunk
    score: float
    rank: int
    source: str


_HEADING_RE = re.compile(r"^(#{1,2})\s+(.+?)\s*$")


def load_markdown_docs(docs_dir: Path | str) -> list[tuple[str, str]]:
    """Verilen dizindeki Markdown dosyalarini ada gore sirali okur."""
    base_dir = Path(docs_dir)
    if not base_dir.is_dir():
        raise FileNotFoundError(f"Dokuman dizini bulunamadi: {base_dir}")

    docs: list[tuple[str, str]] = []
    for path in sorted(base_dir.glob("*.md")):
        content = path.read_text(encoding="utf-8").strip()
        if content:
            docs.append((path.name, content))
    return docs


def _split_sections(doc_name: str, text: str) -> list[tuple[str, str]]:
    """Markdown metnini # ve ## basliklarina gore (baslik, govde) ciftlerine ayirir."""
    default_title = Path(doc_name).stem.replace("_", " ")
    current_section = default_title
    buffer: list[str] = []
    sections: list[tuple[str, str]] = []

    for line in text.splitlines():
        match = _HEADING_RE.match(line)
        if match:
            body = "\n".join(buffer).strip()
            if body:
                sections.append((current_section, body))
            current_section = match.group(2).strip()
            buffer = []
        else:
            buffer.append(line)

    body = "\n".join(buffer).strip()
    if body:
        sections.append((current_section, body))
    return sections


def chunk_markdown(
    doc_name: str,
    text: str,
    max_words: int = 160,
    overlap_words: int = 30,
) -> list[Chunk]:
    """Dokumani once basliklara, uzun bolumleri de ortusmeli pencereyle parcalara ayirir."""
    if max_words <= 0:
        raise ValueError("max_words pozitif olmalidir.")
    if overlap_words < 0 or overlap_words >= max_words:
        raise ValueError("overlap_words 0 ile max_words-1 arasinda olmalidir.")

    chunks: list[Chunk] = []
    idx = 0

    for section, body in _split_sections(doc_name, text):
        words = body.split()
        if not words:
            continue

        if len(words) <= max_words:
            chunk_text = body
            chunks.append(
                Chunk(
                    chunk_id=f"{doc_name}::c{idx:02d}",
                    doc_name=doc_name,
                    section=section,
                    text=chunk_text,
                    word_count=len(words),
                )
            )
            idx += 1
            continue

        step = max_words - overlap_words
        for start in range(0, len(words), step):
            window = words[start : start + max_words]
            if not window:
                break
            chunk_text = " ".join(window)
            chunks.append(
                Chunk(
                    chunk_id=f"{doc_name}::c{idx:02d}",
                    doc_name=doc_name,
                    section=section,
                    text=chunk_text,
                    word_count=len(window),
                )
            )
            idx += 1
            if start + max_words >= len(words):
                break

    return chunks


def build_corpus(
    docs_dir: Path | str,
    max_words: int = 160,
    overlap_words: int = 30,
) -> list[Chunk]:
    """Dizindeki tum Markdown dokumanlarini tek bir parca listesine donusturur."""
    corpus: list[Chunk] = []
    for doc_name, content in load_markdown_docs(docs_dir):
        corpus.extend(chunk_markdown(doc_name, content, max_words=max_words, overlap_words=overlap_words))
    return corpus
