#!/usr/bin/env python3
"""Are the "i-stroke" words counts or measurements? (analyses/i_counts_prereg.md)

    python analyses/i_counts_test.py
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402

SEED, N = 20261219, 10000
RX = re.compile(r"(i+)[nrlm]")


def read():
    meta, tot, hit, strokes = {}, Counter(), Counter(), defaultdict(Counter)
    for line in open(ROOT / "Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            meta[h.group(1)] = (d.get("I"), d.get("L"))
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if not m:
            continue
        f = m.group(1)
        for w in words_of(m.group(4)):
            tot[f] += 1
            r = RX.search(w)
            if r:
                hit[f] += 1
                strokes[meta[f][0]][min(len(r.group(1)), 4)] += 1
    return meta, tot, hit, strokes


def main():
    rng = np.random.default_rng(SEED)
    meta, tot, hit, strokes = read()
    res = {}
    for L, s in (("B", "S"), ("A", "P")):
        pages = [f for f in tot if meta.get(f, (None, None))[1] == L and tot[f] > 0]
        t = np.array([tot[f] for f in pages])
        h = np.array([hit[f] for f in pages])
        lab = np.array([meta[f][0] == s for f in pages])
        stat = lambda m: h[m].sum() / t[m].sum() - h[~m].sum() / t[~m].sum()
        obs = stat(lab)
        null = np.array([stat(rng.permutation(lab)) for _ in range(N)])
        p = (1 + (null >= obs).sum()) / (N + 1)
        res[L] = (h[lab].sum() / t[lab].sum(), h[~lab].sum() / t[~lab].sum(), p, lab.sum(), (~lab).sum())
    ps = sorted(res, key=lambda k: res[k][2])
    holm, run = {}, 0
    for r, k in enumerate(ps):
        run = max(run, min(1, res[k][2] * (2 - r)))
        holm[k] = run
    out = ["# Are the \"i-stroke\" words counts or measurements?", "", "Pre-registration: `analyses/i_counts_prereg.md`.", "",
           "| Test | Target pages | Rate on target | Rate elsewhere (same language) | p | Holm p | Pass |",
           "|---|---|---|---|---|---|---|"]
    for L, nm in (("B", "1. B: recipes vs other B"), ("A", "2. A: pharmacy vs other A")):
        a, b, p, nt, no = res[L]
        out.append(f"| {nm} | {nt} (vs {no}) | {a:.3f} | {b:.3f} | {p:.4f} | {holm[L]:.4f} | {'yes' if holm[L] < 0.05 else 'no'} |")
    out += ["", f"**Decision: {'SUPPORTED' if min(holm.values()) < 0.05 else 'NOT SUPPORTED'}**", "",
            "## Strokes per count-like word, by section (description only)", "",
            "| Section | 1 | 2 | 3 | 4+ | n |", "|---|---|---|---|---|---|"]
    for s in sorted(k for k in strokes if k):
        c = strokes[s]
        n = sum(c.values())
        out.append(f"| {s} | " + " | ".join(f"{c[k] / n:.2f}" for k in (1, 2, 3, 4)) + f" | {n} |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "i_counts_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
