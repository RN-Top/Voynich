#!/usr/bin/env python3
"""Testing other researchers' plant identifications (analyses/published_ids_prereg.md)

    python analyses/published_ids_test.py
"""
import csv
import itertools
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402
from fingerprint_test import MULTI  # noqa: E402

SEED, N = 20261219, 10000
EQUIV = {"cyanus": "centaurea", "violaceae": "viola", "tamus": "dioscorea"}
GALLOWS = {"p", "t", "k", "f", "cth", "ckh", "cph", "cfh"}


def genus(name):
    if not name.strip():
        return None
    g = name.split()[0].lower()
    return EQUIV.get(g, g)


def first_words():
    first, prev_end = {}, True
    for line in open(ROOT / "Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        if re.match(r"<f[^.>]+>\s+<!", line):
            prev_end = True
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),(.)(\w+)>\s+(.*)", line)
        if not m or not m.group(4).startswith("P"):
            continue
        ws = words_of(m.group(5))
        if (m.group(3) == "@" or prev_end) and ws and m.group(1) not in first:
            first[m.group(1)] = ws[0]
        prev_end = "<$>" in m.group(5)
    return first


def lev(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1]


def sim(a, b):
    a, b = MULTI.findall(a), MULTI.findall(b)
    a = a[1:] if a and a[0] in GALLOWS else a
    b = b[1:] if b and b[0] in GALLOWS else b
    return 1 - lev(a, b) / max(1, len(a), len(b))


def main():
    rng = np.random.default_rng(SEED)
    rows = list(csv.DictReader(open(ROOT / "Data/reference/published_plant_ids.csv")))
    both = [(r["folio"], genus(r["sherwood"]), genus(r["elv_petersen"])) for r in rows
            if genus(r["sherwood"]) and genus(r["elv_petersen"])]
    s = np.array([b[1] for b in both])
    e = np.array([b[2] for b in both])
    obs1 = int((s == e).sum())
    null1 = np.array([(s == rng.permutation(e)).sum() for _ in range(N)])
    p1 = (1 + (null1 >= obs1).sum()) / (N + 1)
    first = first_words()
    sh = {r["folio"]: genus(r["sherwood"]) for r in rows if genus(r["sherwood"]) and r["folio"] in first}
    pages = sorted(sh)
    pairs = [(a, b) for a, b in itertools.combinations(pages, 2) if sh[a] == sh[b]]
    obs2 = np.mean([sim(first[a], first[b]) for a, b in pairs])
    allpairs = list(itertools.combinations(pages, 2))
    simall = np.array([sim(first[a], first[b]) for a, b in allpairs])
    null2 = np.array([simall[rng.choice(len(allpairs), len(pairs), replace=False)].mean() for _ in range(N)])
    p2 = (1 + (null2 >= obs2).sum()) / (N + 1)
    ps = sorted([(p1, 1), (p2, 2)])
    holm, run = {}, 0
    for r, (p, k) in enumerate(ps):
        run = max(run, min(1, p * (2 - r)))
        holm[k] = run
    yn = lambda k: "yes" if holm[k] < 0.05 else "no"
    out = ["# Testing other researchers' plant identifications", "", "Pre-registration: `analyses/published_ids_prereg.md`.", "",
           "| Test | Observed | Chance | p | Holm p | Pass |", "|---|---|---|---|---|---|",
           f"| 1. Sherwood and ELV/Petersen name the same genus ({len(both)} pages) | {obs1} | {null1.mean():.2f} | {p1:.4f} | {holm[1]:.4f} | {yn(1)} |",
           f"| 2. Same-genus pages (Sherwood) have similar first words ({len(pairs)} pairs) | {obs2:.3f} | {null2.mean():.3f} | {p2:.4f} | {holm[2]:.4f} | {yn(2)} |",
           "", f"**Decision: test 1 {'SUPPORTED' if holm[1] < 0.05 else 'not supported'}; test 2 {'SUPPORTED' if holm[2] < 0.05 else 'not supported'}**", "",
           "Agreements: " + ", ".join(f"{f} ({g})" for f, g, x in both if g == x), "",
           "Same-genus pairs and first words: " + "; ".join(f"{a} `{first[a]}` / {b} `{first[b]}` ({sh[a]}, {sim(first[a], first[b]):.2f})" for a, b in pairs)]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "published_ids_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
