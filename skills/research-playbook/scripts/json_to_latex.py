#!/usr/bin/env python3
"""Generate reproducible booktabs LaTeX tables directly from result JSONs.

Never hand-transcribe numbers into manuscripts. This script formats method
summaries (mean ± SD or IQM [95% CI]) and optionally bolds the best value per
column according to direction ('higher' or 'lower').
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Sequence


def _escape_latex(text: str) -> str:
    return text.replace("_", r"\_").replace("%", r"\%").replace("&", r"\&")


def render_table(
    rows: Sequence[dict[str, object]],
    columns: Sequence[dict[str, str]],
    caption: str = "",
    label: str = "",
    precision: int = 2,
) -> str:
    """Render a booktabs LaTeX table from structured JSON row dictionaries.

    Each column spec: {"key": "metric_key", "header": "Metric", "direction": "higher"|"lower"|"none"}.
    Each row metric value may be a number or {"value": float, "sd": float} or
    {"value": float, "ci": [low, high]}.
    """
    best: dict[str, float] = {}
    for col in columns:
        direction = col.get("direction", "none")
        if direction not in {"higher", "lower"}:
            continue
        vals: list[float] = []
        for r in rows:
            cell = r.get(col["key"])
            if isinstance(cell, dict) and "value" in cell:
                vals.append(float(cell["value"]))
            elif isinstance(cell, (int, float)):
                vals.append(float(cell))
        if vals:
            best[col["key"]] = max(vals) if direction == "higher" else min(vals)

    col_align = "l" + "c" * len(columns)
    lines = [r"\begin{table}[t]", r"\centering"]
    if caption:
        lines.append(rf"\caption{{{caption}}}")
    if label:
        lines.append(rf"\label{{{label}}}")
    lines.append(rf"\begin{{tabular}}{{{col_align}}}")
    lines.append(r"\toprule")
    header = " & ".join(["Method"] + [c["header"] for c in columns]) + r" \\"
    lines.append(header)
    lines.append(r"\midrule")

    fmt = f"{{:.{precision}f}}"
    for r in rows:
        method = _escape_latex(str(r.get("method", "")))
        cells = [method]
        for col in columns:
            key = col["key"]
            cell = r.get(key)
            val_num: float | None = None
            if isinstance(cell, dict) and "value" in cell:
                val_num = float(cell["value"])
                rendered = fmt.format(val_num)
                if "sd" in cell:
                    rendered += rf" $\pm$ {fmt.format(float(cell['sd']))}"
                elif "ci" in cell and len(cell["ci"]) == 2:
                    lo, hi = float(cell["ci"][0]), float(cell["ci"][1])
                    rendered += f" [{fmt.format(lo)}, {fmt.format(hi)}]"
            elif isinstance(cell, (int, float)):
                val_num = float(cell)
                rendered = fmt.format(val_num)
            else:
                rendered = _escape_latex(str(cell)) if cell is not None else "--"

            if val_num is not None and key in best and val_num == best[key]:
                rendered = rf"\textbf{{{rendered}}}"
            cells.append(rendered)
        lines.append(" & ".join(cells) + r" \\")

    lines.append(r"\bottomrule")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{table}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert result JSON to LaTeX table.")
    parser.add_argument("input", type=Path, help="Input JSON file.")
    parser.add_argument("--precision", type=int, default=2)
    args = parser.parse_args()

    data = json.loads(args.input.read_text(encoding="utf-8"))
    print(
        render_table(
            rows=data["rows"],
            columns=data["columns"],
            caption=data.get("caption", ""),
            label=data.get("label", ""),
            precision=args.precision,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
