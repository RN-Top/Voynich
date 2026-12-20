#!/usr/bin/env python3
"""Do the recipe stars go with the i-stroke words? (analyses/recipe_stars_prereg.md)

    python analyses/recipe_stars_test.py
"""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402

SEED, N = 20261219, 10000
RX = re.compile(r"i+[nrlm]")


def recipes():
    out, cur = defaultdict(list), {}
    for line in open(ROOT / "Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        m = re.match(r"<(f1\d\d[rv])\.(\d+),.(\w+)>\s+(.*)", line)
        if not m or not m.group(3).startswith("P"):
            continue
        f, text = m.group(1), m.group(4)
        if "<%>" in text or f not in cur:
            out[f].append([])
            cur[f] = True
        out[f][-1] += words_of(text)
    return out


def main():
    rng = np.random.default_rng(SEED)
    rec = recipes()
    rows = [r for r in csv.DictReader(open(ROOT / "output/recipe_star_codes.csv")) if r["kept"] == "yes"]
    share, red, page, length = [], [], [], []
    for r in rows:
        codes = r["codes_top_to_bottom"].split()
        ents = rec[r["page"]]
        assert len(ents) == len(codes), (r["page"], len(ents), len(codes))
        for c, ws in zip(codes, ents):
            share.append(np.mean([bool(RX.search(w)) for w in ws]) if ws else 0.0)
            red.append(c == "R")
            page.append(r["page"])
            length.append(len(ws))
    share, red, page, length = map(np.array, (share, red, page, length))
    stat = lambda lab: share[lab].mean() - share[~lab].mean()
    obs = stat(red)
    groups = [np.where(page == p)[0] for p in np.unique(page)]
    null = np.empty(N)
    for k in range(N):
        lab = red.copy()
        for g in groups:
            lab[g] = lab[rng.permutation(g)]
        null[k] = stat(lab)
    p = (1 + (np.abs(null) >= abs(obs)).sum()) / (N + 1)
    out = ["# Do the recipe stars go with the i-stroke words?", "", "Pre-registration: `analyses/recipe_stars_prereg.md`.", "",
           f"Recipes: {len(share)} on {len(groups)} pages ({red.sum()} red-marked stars, {(~red).sum()} plain).", "",
           "| | Red-marked star | Plain star |", "|---|---|---|",
           f"| i-stroke share per recipe | {share[red].mean():.3f} | {share[~red].mean():.3f} |",
           f"| Recipe length (words) | {length[red].mean():.1f} | {length[~red].mean():.1f} |", "",
           f"Difference {obs:+.3f}; two-sided p = {p:.4f} (stars shuffled within page).", "",
           f"**Decision: {'SUPPORTED' if p < 0.05 else 'NOT SUPPORTED'}**"]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "recipe_stars_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
