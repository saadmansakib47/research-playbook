# Scripts

Zero-dependency Python 3 helper scripts for auditing, statistical analysis, and manuscript export, with automated `unittest` coverage.

- [`stats_battery.py`](./stats_battery.py) — Mean ± SD, IQM, hierarchical & stratified bootstrap CIs, exact Clopper–Pearson CI, paired / Welch's *t*-test, Hedges' *g*, Holm–Bonferroni, and JSD.
- [`citation_check.py`](./citation_check.py) — Static BibTeX/LaTeX audit (duplicate keys, missing/unused citations, missing fields/DOI/URL, unprotected uppercase acronyms).
- [`anonymity_scan.py`](./anonymity_scan.py) — Scans text/LaTeX/Markdown/source files for user-supplied identifying terms before double-blind submission.
- [`json_to_latex.py`](./json_to_latex.py) — Renders reproducible `booktabs` LaTeX tables directly from result JSONs with automatic bolding.
- [`test_scripts.py`](./test_scripts.py) — Unit tests covering all 4 scripts.

## Run Tests

```bash
python -W error -m unittest discover -s skills/research-playbook/scripts -p "test_*.py" -v
```
