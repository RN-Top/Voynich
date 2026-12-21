#!/usr/bin/env python3
"""Do the bath pages share words with the zodiac labels? (analyses/bath_zodiac_prereg.md)

    python analyses/bath_zodiac_test.py
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402

SEED, K, NP = 20261220, 3000, 2000


def main():
    rng = np.random.default_rng(SEED)
    meta, pw, zl = {}, defaultdict(list), set()
    for line in open(ROOT / "Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            meta[h.group(1)] = (d.get("I"), d.get("L"))
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if not m:
            continue
        f, loc = m.group(1), m.group(3)
        ws = words_of(m.group(4))
        if meta[f][0] == "Z" and loc.startswith("L"):
            zl.update(ws)
        pw[f] += ws
    zl = sorted(zl)
    zset = set(zl)
    groups = {"bath": [f for f in pw if meta[f][0] == "B"],
              "recipes": [f for f in pw if meta[f][0] == "S"],
              "herbalB": [f for f in pw if meta[f] == ("H", "B")]}

    def coverage(pages, reps):
        toks = np.array([w for f in pages for w in pw[f]])
        return np.mean([len(set(toks[rng.integers(0, len(toks), K)]) & zset) / len(zset) for _ in range(reps)])

    res = {}
    for k, other in ((1, "recipes"), (2, "herbalB")):
        a, b = groups["bath"], groups[other]
        ca, cb = coverage(a, 100), coverage(b, 100)
        obs = ca - cb
        allp = np.array(a + b)
        null = []
        for _ in range(NP):
            perm = rng.permutation(allp)
            null.append(coverage(list(perm[:len(a)]), 20) - coverage(list(perm[len(a):]), 20))
        null = np.array(null)
        res[k] = (ca, cb, (1 + (null >= obs).sum()) / (NP + 1), other, len(a), len(b))
    ps = sorted([(res[1][2], 1), (res[2][2], 2)])
    holm, run = {}, 0
    for r, (p, k) in enumerate(ps):
        run = max(run, min(1, p * (2 - r)))
        holm[k] = run
    out = ["# Do the bath pages share words with the zodiac labels?", "", "Pre-registration: `analyses/bath_zodiac_prereg.md`.", "",
           f"Zodiac label word types: {len(zl)}.", "",
           "| Test | Bath coverage | Comparison coverage | p | Holm p | Pass |", "|---|---|---|---|---|---|"]
    for k in (1, 2):
        ca, cb, p, o, na, nb = res[k]
        out.append(f"| {k}. Bath ({na} pages) vs {o} ({nb} pages) | {ca:.3f} | {cb:.3f} | {p:.4f} | {holm[k]:.4f} | {'yes' if holm[k] < 0.05 else 'no'} |")
    out += ["", f"**Decision: test 1 {'SUPPORTED' if holm[1] < 0.05 else 'not supported'}; test 2 {'SUPPORTED' if holm[2] < 0.05 else 'not supported'}**"]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "bath_zodiac_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
