#!/usr/bin/env python3
"""Extract text from local English I past-paper PDFs."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from pypdf import PdfReader


def iter_pdfs(root: Path, start_year: int, end_year: int):
    for path in root.rglob("*.pdf"):
        match = re.search(r"(19\d{2}|20\d{2})年", path.name)
        if not match:
            continue
        year = int(match.group(1))
        if start_year <= year <= end_year and "英语一" in path.name and "真题" in path.name:
            yield year, path


def extract_text(path: Path) -> str:
    reader = PdfReader(str(path))
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract text from English I PDF past papers.")
    parser.add_argument("root", type=Path, help="Root directory containing PDF files.")
    parser.add_argument("--start-year", type=int, default=2010)
    parser.add_argument("--end-year", type=int, default=2025)
    parser.add_argument("--min-chars", type=int, default=1000, help="Warn if extracted text is shorter.")
    parser.add_argument("--out", type=Path, help="Optional output directory for .txt files.")
    args = parser.parse_args()

    paths = sorted(iter_pdfs(args.root, args.start_year, args.end_year))
    if not paths:
        raise SystemExit("No matching PDFs found.")

    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)

    for year, path in paths:
        text = extract_text(path)
        status = "ok" if len(text) >= args.min_chars else "needs-ocr"
        print(f"{year}\t{status}\t{len(text)} chars\t{path}")
        if args.out:
            suffix = "analysis" if "解析" in path.name else "paper"
            output = args.out / f"{year}-{suffix}.txt"
            output.write_text(text, encoding="utf-8")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
