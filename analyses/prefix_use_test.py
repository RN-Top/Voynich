#!/usr/bin/env python3
"""Do plant pages that open with the same start share a medieval use? (analyses/prefix_use_prereg.md)

    python analyses/prefix_use_test.py
"""
import csv
import itertools
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from fingerprint_test import MULTI  # noqa: E402
from published_ids_test import first_words, genus  # noqa: E402

SEED, N = 20261220, 10000


def main():
    rng = np.random.default_rng(SEED)
    first = first_words()
    use = {r["genus"]: r["use"] for r in csv.DictReader(open(ROOT / "Data/reference/genus_medieval_use.csv"))}
    pages, codes, starts = [], [], []
    for r in csv.DictReader(open(ROOT / "Data/reference/published_plant_ids.csv")):
        g = genus(r["sherwood"])
        if g in use and r["folio"] in first:
            pages.append(r["folio"])
            codes.append(use[g])
            starts.append(tuple(MULTI.findall(first[r["folio"]])[:3]))
    codes = np.array(codes)
    pairs = [(i, j) for i, j in itertools.combinations(range(len(pages)), 2) if starts[i] == starts[j]]
    out = ["# Do plant pages that open with the same start share a medieval use?", "",
           "Pre-registration: `analyses/prefix_use_prereg.md`.", "", f"Pages: {len(pages)}. Same-start pairs: {len(pairs)}.", ""]
    if len(pairs) < 5:
        out.append("**Decision: TOO FEW PAIRS TO DECIDE**")
    else:
        I = np.array([p[0] for p in pairs])
        J = np.array([p[1] for p in pairs])
        obs = (codes[I] == codes[J]).mean()
        null = np.array([(c[I] == c[J]).mean() for c in (rng.permutation(codes) for _ in range(N))])
        p = (1 + (null >= obs).sum()) / (N + 1)
        out += [f"Same use among same-start pairs: {obs:.3f}; chance {null.mean():.3f}; p = {p:.4f}.", "",
                f"**Decision: {'SUPPORTED' if p < 0.05 else 'NOT SUPPORTED'}**"]
    out += ["", "| Start | Page | First word | Use |", "|---|---|---|---|"]
    for i, j in pairs:
        for k in (i, j):
            out.append(f"| {''.join(starts[k])} | {pages[k]} | `{first[pages[k]]}` | {codes[k]} |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "prefix_use_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
