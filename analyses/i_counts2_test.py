#!/usr/bin/env python3
"""i-stroke follow-ups (analyses/i_counts2_prereg.md)

    python analyses/i_counts2_test.py
"""
import re
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402

SEED, N = 20261219, 10000
RX = re.compile(r"(i+)([nrlm])")


def read():
    meta, tot, hit, toks = {}, Counter(), Counter(), []
    entry, prev_end = 0, True
    for line in open(ROOT / "Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            meta[h.group(1)] = (d.get("I"), d.get("L"))
            prev_end = True
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),(.)(\w+)>\s+(.*)", line)
        if not m:
            continue
        f, loc, text = m.group(1), m.group(4), m.group(5)
        ws = words_of(text)
        for w in ws:
            tot[f] += 1
            hit[f] += bool(RX.search(w))
        if loc.startswith("P") and meta[f][0] == "S":
            if m.group(3) == "@" or prev_end:
                entry += 1
            prev_end = "<$>" in text
            for w in ws:
                r = RX.search(w)
                if r:
                    toks.append((f, entry, RX.sub(r"_\2", w, 1), len(r.group(1))))
    return meta, tot, hit, toks


def agreement(toks, counts):
    same = tot = 0
    groups = defaultdict(list)
    for (f, e, fr, _), c in zip(toks, counts):
        groups[(e, fr)].append(c)
    for v in groups.values():
        for a, b in combinations(v, 2):
            tot += 1
            same += a == b
    return same / tot, tot


def rate_test(pages, tot, hit, target, rng):
    t = np.array([tot[f] for f in pages])
    h = np.array([hit[f] for f in pages])
    lab = np.array([target(f) for f in pages])
    stat = lambda m: h[m].sum() / t[m].sum() - h[~m].sum() / t[~m].sum()
    obs = stat(lab)
    null = np.array([stat(rng.permutation(lab)) for _ in range(N)])
    return h[lab].sum() / t[lab].sum(), h[~lab].sum() / t[~lab].sum(), (1 + (null >= obs).sum()) / (N + 1), lab.sum()


def main():
    rng = np.random.default_rng(SEED)
    meta, tot, hit, toks = read()
    counts = np.array([c for *_, c in toks])
    obs1, npairs = agreement(toks, counts)
    bygroup = defaultdict(list)
    for i, (f, e, fr, c) in enumerate(toks):
        bygroup[(f, fr)].append(i)
    null1 = []
    for _ in range(N):
        c = counts.copy()
        for idx in bygroup.values():
            c[idx] = c[rng.permutation(idx)]
        null1.append(agreement(toks, c)[0])
    null1 = np.array(null1)
    p1 = (1 + (null1 >= obs1).sum()) / (N + 1)
    allp = [f for f in tot if tot[f] > 0]
    r2 = rate_test(allp, tot, hit, lambda f: meta[f][0] == "Z", rng)
    r3 = rate_test(allp, tot, hit, lambda f: meta[f][0] in ("A", "C"), rng)
    bp = [f for f in allp if meta[f][1] == "B" and meta[f][0] != "S"]
    r4 = rate_test(bp, tot, hit, lambda f: meta[f][0] == "B", rng)
    raw = {1: p1, 2: r2[2], 3: r3[2], 4: r4[2]}
    order = sorted(raw, key=raw.get)
    holm, run = {}, 0
    for r, k in enumerate(order):
        run = max(run, min(1, raw[k] * (4 - r)))
        holm[k] = run
    yn = lambda k: "yes" if holm[k] < 0.05 else "no"
    out = ["# i-stroke follow-ups", "", "Pre-registration: `analyses/i_counts2_prereg.md`.", "",
           "| Test | Observed | Comparison | p | Holm p | Pass |", "|---|---|---|---|---|---|",
           f"| 1. Same stroke count within a recipe ({npairs} pairs) | {obs1:.3f} | {null1.mean():.3f} (same page, shuffled) | {p1:.4f} | {holm[1]:.4f} | {yn(1)} |",
           f"| 2. Zodiac pages ({r2[3]}) vs all other pages | {r2[0]:.3f} | {r2[1]:.3f} | {r2[2]:.4f} | {holm[2]:.4f} | {yn(2)} |",
           f"| 3. Star/astronomical pages ({r3[3]}) vs all other pages | {r3[0]:.3f} | {r3[1]:.3f} | {r3[2]:.4f} | {holm[3]:.4f} | {yn(3)} |",
           f"| 4. Bath pages ({r4[3]}) vs other B pages (no recipes) | {r4[0]:.3f} | {r4[1]:.3f} | {r4[2]:.4f} | {holm[4]:.4f} | {yn(4)} |",
           "", "**Decision: " + "; ".join(f"test {k} {'SUPPORTED' if holm[k] < 0.05 else 'not supported'}" for k in (1, 2, 3, 4)) + "**"]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "i_counts2_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
