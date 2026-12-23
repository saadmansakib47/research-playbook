#!/usr/bin/env python3
"""Static BibTeX & LaTeX citation hygiene checker (zero dependencies).

Checks:
- Duplicate BibTeX keys
- Cited keys missing from .bib
- Unused .bib entries
- Missing required metadata fields (author, title, year, doi/url warning)
- Unprotected uppercase acronyms in titles (e.g., PPO, ISO, CAV, UDS, LLM)

Note: Static checks do NOT replace opening and verifying each source directly.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ENTRY_RE = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.IGNORECASE)
FIELD_RE = re.compile(r"(\w+)\s*=\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\"[^\"]*\"|\w+)", re.DOTALL)
CITE_RE = re.compile(r"\\cite\w*(?:\[[^\]]*\])*\{([^}]+)\}")
ACRONYM_RE = re.compile(r"\b([A-Z]{2,}(?:s)?)\b")


def parse_bib(text: str) -> tuple[dict[str, dict[str, str]], list[str]]:
    """Parse BibTeX entries and detect duplicate keys."""
    entries: dict[str, dict[str, str]] = {}
    duplicates: list[str] = []
    matches = list(ENTRY_RE.finditer(text))
    for i, m in enumerate(matches):
        entry_type = m.group(1).lower()
        key = m.group(2)
        if entry_type in {"comment", "preamble", "string"}:
            continue
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body = text[start:end]
        fields: dict[str, str] = {"_type": entry_type}
        for fm in FIELD_RE.finditer(body):
            fname = fm.group(1).lower()
            val = fm.group(2).strip()
            if (val.startswith("{") and val.endswith("}")) or (
                val.startswith('"') and val.endswith('"')
            ):
                val = val[1:-1].strip()
            fields[fname] = val
        if key in entries:
            duplicates.append(key)
            continue
        entries[key] = fields
    return entries, duplicates


def extract_citations(tex_text: str) -> set[str]:
    """Extract cited BibTeX keys from LaTeX text, ignoring % comments."""
    cleaned = "\n".join(line.split("%", 1)[0] for line in tex_text.splitlines())
    keys: set[str] = set()
    for m in CITE_RE.finditer(cleaned):
        for k in m.group(1).split(","):
            ks = k.strip()
            if ks:
                keys.add(ks)
    return keys


def find_unprotected_acronyms(title: str) -> list[str]:
    """Find uppercase acronyms in a BibTeX title not wrapped in braces {...}."""
    stripped = re.sub(r"\{[^{}]*\}", "", title)
    return sorted(set(ACRONYM_RE.findall(stripped)))


def check_citations(bib_text: str, tex_text: str | None = None) -> dict[str, object]:
    entries, duplicates = parse_bib(bib_text)
    missing_fields: dict[str, list[str]] = {}
    missing_identifier: list[str] = []
    unprotected_acronyms: dict[str, list[str]] = {}

    for key, fields in entries.items():
        req = ["author", "title", "year"]
        miss = [f for f in req if not fields.get(f)]
        if miss:
            missing_fields[key] = miss
        if not fields.get("doi") and not fields.get("url"):
            missing_identifier.append(key)
        acros = find_unprotected_acronyms(fields.get("title", ""))
        if acros:
            unprotected_acronyms[key] = acros

    missing_in_bib: list[str] = []
    unused_in_tex: list[str] = []
    if tex_text is not None:
        cited = extract_citations(tex_text)
        missing_in_bib = sorted(cited - set(entries))
        unused_in_tex = sorted(set(entries) - cited)

    return {
        "entry_count": len(entries),
        "duplicate_keys": sorted(set(duplicates)),
        "missing_in_bib": missing_in_bib,
        "unused_in_tex": unused_in_tex,
        "missing_required_fields": missing_fields,
        "missing_doi_and_url": sorted(missing_identifier),
        "unprotected_acronyms": unprotected_acronyms,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Check BibTeX & LaTeX citation hygiene.")
    parser.add_argument("bib", type=Path, help="Path to .bib file.")
    parser.add_argument("--tex", type=Path, nargs="*", default=[], help="Optional .tex files.")
    args = parser.parse_args()

    bib_text = args.bib.read_text(encoding="utf-8")
    tex_text = (
        "\n".join(p.read_text(encoding="utf-8") for p in args.tex) if args.tex else None
    )
    report = check_citations(bib_text, tex_text)
    print(json.dumps(report, indent=2))
    has_errors = bool(
        report["duplicate_keys"]
        or report["missing_in_bib"]
        or report["missing_required_fields"]
    )
    return 1 if has_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
