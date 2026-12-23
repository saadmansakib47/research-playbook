#!/usr/bin/env python3
"""Unit tests for research-playbook helper scripts."""

from __future__ import annotations

import math
import unittest

import anonymity_scan
import citation_check
import json_to_latex
import stats_battery


class TestStatsBattery(unittest.TestCase):
    def test_mean_and_sd(self) -> None:
        mu, sd = stats_battery.mean_and_sd([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0])
        self.assertAlmostEqual(mu, 5.0, places=9)
        self.assertAlmostEqual(sd, math.sqrt(32.0 / 7.0), places=9)

    def test_iqm_exact_and_outlier_robust(self) -> None:
        self.assertAlmostEqual(stats_battery.iqm([1, 2, 3, 4, 5, 6, 7, 1000]), 4.5, places=9)

    def test_welch_and_paired_ttest(self) -> None:
        a = [10.0, 11.0, 12.0, 13.0, 14.0]
        b = [8.0, 9.0, 10.0, 11.0, 12.0]
        w = stats_battery.welch_ttest(a, b)
        p = stats_battery.paired_ttest(a, b)
        self.assertAlmostEqual(w["diff"], 2.0, places=9)
        self.assertLess(w["p"], 0.1)
        self.assertTrue(math.isinf(p["t"]))
        self.assertEqual(p["p"], 0.0)

    def test_hedges_g_sign_and_value(self) -> None:
        a = [10.0, 12.0, 14.0, 16.0]
        b = [6.0, 8.0, 10.0, 12.0]
        g = stats_battery.hedges_g(a, b, paired=False)
        self.assertGreater(g, 1.0)
        self.assertAlmostEqual(g, -stats_battery.hedges_g(b, a, paired=False), places=9)

    def test_clopper_pearson_ci_bounds(self) -> None:
        lo0, hi0 = stats_battery.clopper_pearson_ci(0, 10, alpha=0.05)
        self.assertEqual(lo0, 0.0)
        self.assertAlmostEqual(hi0, 1.0 - 0.025 ** (1.0 / 10.0), places=6)

        lo_all, hi_all = stats_battery.clopper_pearson_ci(10, 10, alpha=0.05)
        self.assertEqual(hi_all, 1.0)
        self.assertAlmostEqual(lo_all, 0.025 ** (1.0 / 10.0), places=6)

    def test_holm_bonferroni(self) -> None:
        res = stats_battery.holm_bonferroni([0.01, 0.04, 0.03], alpha=0.05)
        self.assertAlmostEqual(res[0]["p_adj"], 0.03, places=9)
        self.assertTrue(res[0]["reject"])
        self.assertAlmostEqual(res[1]["p_adj"], 0.06, places=9)
        self.assertFalse(res[1]["reject"])
        self.assertAlmostEqual(res[2]["p_adj"], 0.06, places=9)
        self.assertFalse(res[2]["reject"])

    def test_hierarchical_and_stratified_bootstrap(self) -> None:
        clusters = [[1.0, 1.2, 0.8], [5.0, 5.1, 4.9], [9.0, 8.8, 9.2]]
        lo1, hi1 = stats_battery.hierarchical_bootstrap_ci(
            clusters, stats_battery.iqm, n_boot=500, seed=42
        )
        lo2, hi2 = stats_battery.hierarchical_bootstrap_ci(
            clusters, stats_battery.iqm, n_boot=500, seed=42
        )
        self.assertEqual((lo1, hi1), (lo2, hi2))
        self.assertLessEqual(lo1, hi1)

        s_lo, s_hi = stats_battery.stratified_bootstrap_ci(
            clusters, stats_battery.iqm, n_boot=500, seed=42
        )
        self.assertLessEqual(s_lo, s_hi)

    def test_jsd(self) -> None:
        self.assertAlmostEqual(
            stats_battery.jensen_shannon_divergence([0.5, 0.5], [0.5, 0.5]), 0.0, places=9
        )
        self.assertAlmostEqual(
            stats_battery.jensen_shannon_divergence([1.0, 0.0], [0.0, 1.0]), 1.0, places=9
        )


class TestCitationCheck(unittest.TestCase):
    def test_detects_missing_unused_acronyms_and_duplicates(self) -> None:
        bib = """
        @article{good2025,
          author = {Doe, Jane},
          title = {Reliable {PPO} for {CAVs}},
          year = {2025},
          doi = {10.1000/xyz}
        }
        @article{bad2026,
          author = {Roe, John},
          title = {Unprotected ISO and UDS Study},
          year = {2026}
        }
        @article{good2025,
          author = {Dup},
          title = {Dup},
          year = {2025}
        }
        """
        tex = r"See \cite{good2025,phantom2099} % \cite{bad2026}"
        rep = citation_check.check_citations(bib, tex)
        self.assertEqual(rep["duplicate_keys"], ["good2025"])
        self.assertEqual(rep["missing_in_bib"], ["phantom2099"])
        self.assertEqual(rep["unused_in_tex"], ["bad2026"])
        self.assertEqual(rep["missing_doi_and_url"], ["bad2026"])
        self.assertEqual(rep["unprotected_acronyms"], {"bad2026": ["ISO", "UDS"]})


class TestAnonymityScan(unittest.TestCase):
    def test_detects_leaks_case_insensitive(self) -> None:
        text = "Author: Jane Doe\nClean line\nhttps://github.com/myhandle/repo"
        hits = anonymity_scan.scan_text(text, ["jane doe", "myhandle"])
        self.assertEqual(len(hits), 2)
        self.assertEqual(hits[0]["line"], 1)
        self.assertEqual(hits[1]["line"], 3)


class TestJsonToLatex(unittest.TestCase):
    def test_renders_bold_best_and_ci(self) -> None:
        rows = [
            {"method": "base_line", "score": {"value": 0.70, "ci": [0.65, 0.75]}},
            {"method": "proposed", "score": {"value": 0.85, "ci": [0.80, 0.90]}},
        ]
        cols = [{"key": "score", "header": "IQM", "direction": "higher"}]
        tex = json_to_latex.render_table(rows, cols, caption="Demo", label="tab:demo")
        self.assertIn(r"base\_line", tex)
        self.assertIn(r"\textbf{0.85 [0.80, 0.90]}", tex)
        self.assertIn(r"\bottomrule", tex)


if __name__ == "__main__":
    unittest.main()
