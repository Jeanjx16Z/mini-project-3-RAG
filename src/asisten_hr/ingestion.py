import argparse
import json
from pathlib import Path

import pymupdf


CHUNK_SIZE = 120
OVERLAP = 30
OUTPUT = Path("data/processed/thr_chunks.jsonl")


def page_words(page):
    """Linearize a ruled fraction followed by multiplication on its upper line."""
    text = " ".join(page.get_text("text", sort=True).split())
    words = page.get_text("words", sort=True)
    for drawing in page.get_drawings():
        bar = drawing["rect"]
        if not (0 < bar.height <= 1 and bar.width > 10):
            continue
        upper = sorted((w for w in words if abs(w[3] - bar.y1) <= 2
                        and w[0] >= bar.x0 - 1), key=lambda w: w[0])
        numerator = [w[4] for w in upper if w[2] <= bar.x1 + 1]
        right = [w[4] for w in upper if w[0] >= bar.x1]
        lower = [w for w in words if bar.y1 < w[1] <= bar.y1 + 12
                 and bar.x0 <= w[0] < w[2] <= bar.x1]
        if not numerator or right[:1] not in (["x"], ["×"]) or len(lower) != 1:
            continue
        denominator = lower[0][4]
        if not denominator.isdecimal():
            continue
        original = " ".join([*numerator, *right, denominator])
        if text.count(original) == 1:
            fraction = f"({' '.join(numerator)} / {denominator})"
            text = text.replace(original, " ".join([fraction, *right]))
    return text.split()


def ingest_pdf(pdf_path):
    """Extract overlapping word chunks within each PDF page."""
    source = Path(pdf_path).name
    chunks = []
    with pymupdf.open(pdf_path) as document:
        for page_number, page in enumerate(document, start=1):
            words = page_words(page)
            for start in range(0, len(words), CHUNK_SIZE - OVERLAP):
                end = start + CHUNK_SIZE
                chunks.append({
                    "chunk_id": f"{source}:p{page_number}:w{start}",
                    "source": source,
                    "page": page_number,
                    "text": " ".join(words[start:end]),
                })
                if end >= len(words):
                    break
    return chunks


def main():
    parser = argparse.ArgumentParser(description="Ekstrak chunk per halaman PDF.")
    parser.add_argument("pdf_path", type=Path)
    args = parser.parse_args()
    chunks = ingest_pdf(args.pdf_path)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8") as output:
        for chunk in chunks:
            output.write(json.dumps(chunk, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
