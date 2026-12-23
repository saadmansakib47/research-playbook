#!/usr/bin/env python3
"""Double-blind anonymity leak scanner (zero dependencies for text/LaTeX/MD).

Scans files for user-supplied identifying terms (author names, emails,
affiliations, GitHub handles/URLs, grant IDs, local paths) and exits non-zero
if any leak is found.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Sequence

DEFAULT_EXTENSIONS = {".tex", ".bib", ".md", ".txt", ".py", ".json", ".yaml", ".yml"}


def scan_text(text: str, terms: Sequence[str], case_sensitive: bool = False) -> list[dict[str, object]]:
    """Return line-level hits for any forbidden identifying term."""
    flags = 0 if case_sensitive else re.IGNORECASE
    patterns = [(t, re.compile(re.escape(t), flags)) for t in terms if t.strip()]
    hits: list[dict[str, object]] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for term, pat in patterns:
            if pat.search(line):
                hits.append({"line": lineno, "term": term, "excerpt": line.strip()[:160]})
    return hits


def scan_paths(
    paths: Sequence[Path],
    terms: Sequence[str],
    extensions: set[str] | None = None,
    case_sensitive: bool = False,
) -> list[dict[str, object]]:
    """Recursively scan files/directories for identifying terms."""
    exts = extensions if extensions is not None else DEFAULT_EXTENSIONS
    results: list[dict[str, object]] = []
    for target in paths:
        files = [target] if target.is_file() else sorted(target.rglob("*"))
        for f in files:
            if not f.is_file() or f.suffix.lower() not in exts:
                continue
            try:
                content = f.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for hit in scan_text(content, terms, case_sensitive=case_sensitive):
                results.append({"file": str(f), **hit})
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan text/LaTeX files for anonymity leaks.")
    parser.add_argument("paths", type=Path, nargs="+", help="Files or directories to scan.")
    parser.add_argument(
        "--term",
        action="append",
        required=True,
        help="Forbidden identifying term (repeatable).",
    )
    parser.add_argument("--case-sensitive", action="store_true")
    args = parser.parse_args()

    hits = scan_paths(args.paths, args.term, case_sensitive=args.case_sensitive)
    print(json.dumps({"leak_count": len(hits), "leaks": hits}, indent=2))
    return 1 if hits else 0


if __name__ == "__main__":
    raise SystemExit(main())
