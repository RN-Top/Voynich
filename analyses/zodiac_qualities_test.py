#!/usr/bin/env python3
"""Zodiac figures vs light degrees (analyses/zodiac_qualities_prereg.md)

    python analyses/zodiac_qualities_test.py
"""
import csv
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parent.parent
LIGHT = {"Aries": 14, "Taurus": 15, "Gemini": 15, "Cancer": 20, "Leo": 5, "Virgo": 9, "Libra": 19,
         "Scorpio": 13, "Sagittarius": 23, "Pisces": 9.3}
SEED, N = 20261218, 100_000


def main():
    rows = list(csv.DictReader(open(ROOT / "output" / "zodiac_figure_codes.csv")))
    L = np.array([LIGHT[r["sign"]] for r in rows])
    rng = np.random.default_rng(SEED)
    res = []
    for col in ["clothed_share", "tub_share"]:
        x = np.array([float(r[col]) for r in rows])
        r = spearmanr(x, L).correlation
        null = np.array([spearmanr(rng.permutation(x), L).correlation for _ in range(N)])
        p = (np.sum(np.abs(null) >= abs(r)) + 1) / (N + 1)
        res.append((col, r, p))
    ps = sorted([(p, i) for i, (_, _, p) in enumerate(res)])
    holm, run = [0, 0], 0
    for k, (p, i) in enumerate(ps):
        run = max(run, min(1, (2 - k) * p))
        holm[i] = run
    out = ["# Zodiac figures vs light degrees", "", "Pre-registration: `analyses/zodiac_qualities_prereg.md`; codes "
           "`output/zodiac_figure_codes.csv`.", "", "| Test | Spearman r | p | p (Holm) | Result |", "|---|---|---|---|---|"]
    for (col, r, p), h in zip(res, holm):
        out.append(f"| {col} vs light degrees | {r:+.2f} | {p:.3g} | {h:.3g} | {'SUPPORTED' if h < 0.01 else 'NOT SUPPORTED'} |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "zodiac_qualities_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
