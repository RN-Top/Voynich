#!/usr/bin/env python3
"""Do plants with the same medieval use have similar text? (analyses/same_use_prereg.md)

    python analyses/same_use_test.py
"""
import csv
import itertools
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402
from published_ids_test import genus  # noqa: E402

SEED, N = 20261219, 10000


def main():
    rng = np.random.default_rng(SEED)
    lang, words = {}, defaultdict(set)
    for line in open(ROOT / "Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            lang[h.group(1)] = dict(re.findall(r"\$(\w)=(\w+)", h.group(2))).get("L")
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if m:
            words[m.group(1)] |= set(words_of(m.group(4)))
    use = {r["genus"]: r["use"] for r in csv.DictReader(open(ROOT / "Data/reference/genus_medieval_use.csv"))}
    pages, codes = [], []
    for r in csv.DictReader(open(ROOT / "Data/reference/published_plant_ids.csv")):
        g = genus(r["sherwood"])
        if g in use and words.get(r["folio"]) and lang.get(r["folio"]) in ("A", "B"):
            pages.append(r["folio"])
            codes.append(use[g])
    codes = np.array(codes)
    L = np.array([lang[p] for p in pages])
    n = len(pages)
    J = np.zeros((n, n))
    for i, j in itertools.combinations(range(n), 2):
        a, b = words[pages[i]], words[pages[j]]
        J[i, j] = J[j, i] = len(a & b) / len(a | b)
    iu = np.triu_indices(n, 1)
    samelang = (L[:, None] == L[None])[iu]

    def stat(c):
        same = (c[:, None] == c[None])[iu]
        v = J[iu]
        return v[samelang & same].mean() - v[samelang & ~same].mean()
    obs = stat(codes)
    null = np.empty(N)
    groups = [np.where(L == g)[0] for g in ("A", "B")]
    for k in range(N):
        c = codes.copy()
        for g in groups:
            c[g] = c[rng.permutation(g)]
        null[k] = stat(c)
    p = (1 + (null >= obs).sum()) / (N + 1)
    same = (codes[:, None] == codes[None])[iu]
    out = ["# Do plants with the same medieval use have similar text?", "", "Pre-registration: `analyses/same_use_prereg.md`.", "",
           f"Pages with a use code: {n} (A {int((L == 'A').sum())}, B {int((L == 'B').sum())}). "
           "Uses: " + ", ".join(f"{u} {c}" for u, c in sorted(Counter(codes).items())), "",
           "| | Mean word overlap (same-language pairs) |", "|---|---|",
           f"| Same use | {J[iu][samelang & same].mean():.4f} |", f"| Different use | {J[iu][samelang & ~same].mean():.4f} |", "",
           f"Difference {obs:+.4f}; p = {p:.4f}.", "", f"**Decision: {'SUPPORTED' if p < 0.05 else 'NOT SUPPORTED'}**"]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "same_use_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
