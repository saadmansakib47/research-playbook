#!/usr/bin/env python3
"""Zero-dependency statistical battery for empirical CS/AI/systems research.

Provides:
- Mean ± sample SD and Interquartile Mean (IQM)
- Hierarchical (cluster) bootstrap and stratified bootstrap CIs
- Exact Clopper-Pearson binomial CI for failure/success rates
- Paired t-test and Welch's unpaired t-test with exact two-sided p-values
- Hedges' g effect size (paired and unpaired, small-sample corrected)
- Holm-Bonferroni multiple-comparison adjustment
- Jensen-Shannon divergence (base 2, in [0, 1])

Can be imported as a module or run via CLI on a JSON input file.
"""

from __future__ import annotations

import argparse
import json
import math
import random
from pathlib import Path
from typing import Callable, Iterable, Sequence


def _betacf(a: float, b: float, x: float) -> float:
    """Continued fraction for regularized incomplete beta function (Lentz)."""
    max_iter = 200
    eps = 3.0e-12
    fpmin = 1.0e-300

    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < fpmin:
        d = fpmin
    d = 1.0 / d
    h = d

    for m in range(1, max_iter + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        h *= d * c

        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps:
            break

    return h


def betainc(a: float, b: float, x: float) -> float:
    """Regularized incomplete beta function I_x(a, b)."""
    if x < 0.0 or x > 1.0:
        raise ValueError("x must be in [0, 1]")
    if x == 0.0:
        return 0.0
    if x == 1.0:
        return 1.0

    ln_bt = (
        math.lgamma(a + b)
        - math.lgamma(a)
        - math.lgamma(b)
        + a * math.log(x)
        + b * math.log(1.0 - x)
    )
    bt = math.exp(ln_bt)
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def mean_and_sd(values: Sequence[float]) -> tuple[float, float]:
    """Return sample mean and sample standard deviation (ddof=1)."""
    n = len(values)
    if n < 1:
        raise ValueError("values must be non-empty")
    mu = math.fsum(values) / n
    if n == 1:
        return mu, 0.0
    var = math.fsum((x - mu) ** 2 for x in values) / (n - 1)
    return mu, math.sqrt(var)


def iqm(values: Sequence[float]) -> float:
    """Compute Interquartile Mean (25% trimmed mean with linear boundary weights)."""
    n = len(values)
    if n < 1:
        raise ValueError("values must be non-empty")
    if n < 4:
        return math.fsum(values) / n

    s = sorted(values)
    lo = 0.25 * n
    hi = 0.75 * n
    total = 0.0
    weight_sum = 0.0

    for i, x in enumerate(s):
        start = float(i)
        end = float(i + 1)
        overlap = min(end, hi) - max(start, lo)
        if overlap > 0.0:
            total += overlap * x
            weight_sum += overlap

    return total / weight_sum


def _student_t_two_sided_p(t_stat: float, df: float) -> float:
    if df <= 0.0:
        raise ValueError("degrees of freedom must be positive")
    if math.isinf(t_stat):
        return 0.0
    x = df / (df + t_stat * t_stat)
    return min(1.0, max(0.0, betainc(df / 2.0, 0.5, x)))


def welch_ttest(a: Sequence[float], b: Sequence[float]) -> dict[str, float]:
    """Two-sided Welch's t-test for unpaired samples."""
    n1, n2 = len(a), len(b)
    if n1 < 2 or n2 < 2:
        raise ValueError("each sample requires at least 2 observations")
    m1, s1 = mean_and_sd(a)
    m2, s2 = mean_and_sd(b)
    v1 = (s1 * s1) / n1
    v2 = (s2 * s2) / n2
    se_sq = v1 + v2
    if se_sq == 0.0:
        t_stat = 0.0 if m1 == m2 else math.copysign(math.inf, m1 - m2)
        df = float(n1 + n2 - 2)
    else:
        t_stat = (m1 - m2) / math.sqrt(se_sq)
        df = (se_sq * se_sq) / ((v1 * v1) / (n1 - 1) + (v2 * v2) / (n2 - 1))
    p_val = _student_t_two_sided_p(t_stat, df)
    return {"t": t_stat, "df": df, "p": p_val, "diff": m1 - m2}


def paired_ttest(a: Sequence[float], b: Sequence[float]) -> dict[str, float]:
    """Two-sided paired t-test for matched observations."""
    if len(a) != len(b):
        raise ValueError("paired samples must have equal length")
    n = len(a)
    if n < 2:
        raise ValueError("paired test requires at least 2 pairs")
    diffs = [x - y for x, y in zip(a, b)]
    md, sd = mean_and_sd(diffs)
    df = float(n - 1)
    if sd == 0.0:
        t_stat = 0.0 if md == 0.0 else math.copysign(math.inf, md)
    else:
        t_stat = md / (sd / math.sqrt(n))
    p_val = _student_t_two_sided_p(t_stat, df)
    return {"t": t_stat, "df": df, "p": p_val, "diff": md}


def hedges_g(a: Sequence[float], b: Sequence[float], paired: bool = False) -> float:
    """Small-sample bias-corrected Hedges' g effect size."""
    if paired:
        if len(a) != len(b):
            raise ValueError("paired samples must have equal length")
        n = len(a)
        if n < 2:
            raise ValueError("at least 2 pairs required")
        diffs = [x - y for x, y in zip(a, b)]
        md, sd = mean_and_sd(diffs)
        if sd == 0.0:
            return 0.0
        j = 1.0 - 3.0 / (4.0 * (n - 1) - 1.0)
        return (md / sd) * j

    n1, n2 = len(a), len(b)
    if n1 < 2 or n2 < 2:
        raise ValueError("each sample requires at least 2 observations")
    m1, s1 = mean_and_sd(a)
    m2, s2 = mean_and_sd(b)
    df = n1 + n2 - 2
    s_pooled = math.sqrt((((n1 - 1) * s1 * s1) + ((n2 - 1) * s2 * s2)) / df)
    if s_pooled == 0.0:
        return 0.0
    j = 1.0 - 3.0 / (4.0 * df - 1.0)
    return ((m1 - m2) / s_pooled) * j


def _binom_pmf_log(k: int, n: int, p: float) -> float:
    return (
        math.lgamma(n + 1)
        - math.lgamma(k + 1)
        - math.lgamma(n - k + 1)
        + k * math.log(p)
        + (n - k) * math.log(1.0 - p)
    )


def _binom_cdf_upper(k: int, n: int, p: float) -> float:
    """P(X >= k) for X ~ Binomial(n, p)."""
    if k <= 0:
        return 1.0
    if k > n:
        return 0.0
    if p <= 0.0:
        return 0.0
    if p >= 1.0:
        return 1.0
    return math.fsum(math.exp(_binom_pmf_log(i, n, p)) for i in range(k, n + 1))


def _binom_cdf_lower(k: int, n: int, p: float) -> float:
    """P(X <= k) for X ~ Binomial(n, p)."""
    if k < 0:
        return 0.0
    if k >= n:
        return 1.0
    if p <= 0.0:
        return 1.0
    if p >= 1.0:
        return 0.0
    return math.fsum(math.exp(_binom_pmf_log(i, n, p)) for i in range(0, k + 1))


def clopper_pearson_ci(k: int, n: int, alpha: float = 0.05) -> tuple[float, float]:
    """Exact Clopper-Pearson (1 - alpha) confidence interval for proportion k/n."""
    if n < 1 or k < 0 or k > n:
        raise ValueError("require n >= 1 and 0 <= k <= n")
    if not (0.0 < alpha < 1.0):
        raise ValueError("alpha must be in (0, 1)")

    tail = alpha / 2.0
    if k == 0:
        low = 0.0
    else:
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if _binom_cdf_upper(k, n, mid) < tail:
                lo = mid
            else:
                hi = mid
        low = 0.5 * (lo + hi)

    if k == n:
        high = 1.0
    else:
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if _binom_cdf_lower(k, n, mid) > tail:
                lo = mid
            else:
                hi = mid
        high = 0.5 * (lo + hi)

    return low, high


def holm_bonferroni(
    p_values: Sequence[float], alpha: float = 0.05
) -> list[dict[str, float | bool]]:
    """Holm-Bonferroni step-down adjustment returning adjusted p and reject flags."""
    m = len(p_values)
    if m == 0:
        return []
    indexed = sorted(enumerate(p_values), key=lambda pair: pair[1])
    adj = [0.0] * m
    running_max = 0.0
    for rank, (orig_idx, p) in enumerate(indexed):
        val = min(1.0, p * (m - rank))
        running_max = max(running_max, val)
        adj[orig_idx] = running_max
    return [{"p_raw": p_values[i], "p_adj": adj[i], "reject": adj[i] < alpha} for i in range(m)]


def _percentile(sorted_vals: Sequence[float], q: float) -> float:
    n = len(sorted_vals)
    pos = q * (n - 1)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return sorted_vals[lo]
    frac = pos - lo
    return sorted_vals[lo] * (1.0 - frac) + sorted_vals[hi] * frac


def hierarchical_bootstrap_ci(
    clusters: Sequence[Sequence[float]],
    stat_fn: Callable[[Sequence[float]], float] = iqm,
    n_boot: int = 10000,
    alpha: float = 0.05,
    seed: int = 0,
) -> tuple[float, float]:
    """Hierarchical (cluster) bootstrap CI for observations nested in seeds/runs.

    Outer level resamples clusters (seeds) with replacement; inner level resamples
    observations (episodes) within each selected cluster with replacement.
    """
    if not clusters or any(len(c) == 0 for c in clusters):
        raise ValueError("clusters must be non-empty and contain non-empty sequences")
    rng = random.Random(seed)
    n_clusters = len(clusters)
    samples: list[float] = []
    for _ in range(n_boot):
        flat: list[float] = []
        for _ in range(n_clusters):
            c = clusters[rng.randrange(n_clusters)]
            m = len(c)
            flat.extend(c[rng.randrange(m)] for _ in range(m))
        samples.append(stat_fn(flat))
    samples.sort()
    return _percentile(samples, alpha / 2.0), _percentile(samples, 1.0 - alpha / 2.0)


def stratified_bootstrap_ci(
    strata: Sequence[Sequence[float]],
    stat_fn: Callable[[Sequence[float]], float] = iqm,
    n_boot: int = 10000,
    alpha: float = 0.05,
    seed: int = 0,
) -> tuple[float, float]:
    """Stratified bootstrap CI preserving per-stratum sample sizes."""
    if not strata or any(len(s) == 0 for s in strata):
        raise ValueError("strata must be non-empty and contain non-empty sequences")
    rng = random.Random(seed)
    samples: list[float] = []
    for _ in range(n_boot):
        flat: list[float] = []
        for s in strata:
            m = len(s)
            flat.extend(s[rng.randrange(m)] for _ in range(m))
        samples.append(stat_fn(flat))
    samples.sort()
    return _percentile(samples, alpha / 2.0), _percentile(samples, 1.0 - alpha / 2.0)


def _kl_base2(p: Iterable[float], q: Iterable[float]) -> float:
    total = 0.0
    for pi, qi in zip(p, q):
        if pi > 0.0:
            total += pi * math.log2(pi / qi)
    return total


def jensen_shannon_divergence(p: Sequence[float], q: Sequence[float]) -> float:
    """Base-2 Jensen-Shannon divergence in [0, 1] between discrete distributions."""
    if len(p) != len(q) or len(p) == 0:
        raise ValueError("distributions must have equal non-zero length")
    sp, sq = math.fsum(p), math.fsum(q)
    if sp <= 0.0 or sq <= 0.0:
        raise ValueError("distribution sums must be positive")
    pn = [x / sp for x in p]
    qn = [x / sq for x in q]
    mn = [0.5 * (pi + qi) for pi, qi in zip(pn, qn)]
    return 0.5 * (_kl_base2(pn, mn) + _kl_base2(qn, mn))


def main() -> int:
    parser = argparse.ArgumentParser(description="Run statistical battery on a JSON file.")
    parser.add_argument("input", type=Path, help="Input JSON with 'methods' and optional 'comparisons'.")
    parser.add_argument("--n-boot", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    data = json.loads(args.input.read_text(encoding="utf-8"))
    methods: dict[str, list[float]] = data["methods"]
    out: dict[str, object] = {"summaries": {}, "comparisons": []}

    for name, vals in methods.items():
        mu, sd = mean_and_sd(vals)
        lo, hi = stratified_bootstrap_ci([vals], iqm, n_boot=args.n_boot, seed=args.seed)
        out["summaries"][name] = {
            "n": len(vals),
            "mean": mu,
            "sd": sd,
            "iqm": iqm(vals),
            "iqm_ci95": [lo, hi],
        }

    comps = data.get("comparisons", [])
    if comps:
        raw_ps: list[float] = []
        rows: list[dict[str, object]] = []
        for c in comps:
            a, b = methods[c["a"]], methods[c["b"]]
            paired = bool(c.get("paired", False))
            res = paired_ttest(a, b) if paired else welch_ttest(a, b)
            g = hedges_g(a, b, paired=paired)
            raw_ps.append(res["p"])
            rows.append({**c, "paired": paired, **res, "hedges_g": g})
        adj = holm_bonferroni(raw_ps)
        for row, a_info in zip(rows, adj):
            row["p_holm"] = a_info["p_adj"]
            row["reject_0_05"] = a_info["reject"]
        out["comparisons"] = rows

    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
