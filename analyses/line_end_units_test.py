#!/usr/bin/env python3
"""Are the line-final "m" words units of measure? (analyses/line_end_units_prereg.md)

    python analyses/line_end_units_test.py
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
RX = re.compile(r"i+[nrlm]")


def main():
    rng = np.random.default_rng(SEED)
    meta, lines = {}, defaultdict(list)
    for line in open(ROOT / "Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            meta[h.group(1)] = (d.get("I"), d.get("L"))
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if m and m.group(3).startswith("P"):
            ws = words_of(m.group(4))
            if len(ws) >= 3:
                lines[m.group(1)].append(ws)
    pages = [f for f in lines if meta[f][1] == "B"]
    n = np.array([len(lines[f]) for f in pages])
    k = np.array([sum(l[-1].endswith("m") for l in lines[f]) for f in pages])
    lab = np.array([meta[f][0] == "S" for f in pages])
    stat = lambda m: k[m].sum() / n[m].sum() - k[~m].sum() / n[~m].sum()
    obs1 = stat(lab)
    null1 = np.array([stat(rng.permutation(lab)) for _ in range(N)])
    p1 = (1 + (null1 >= obs1).sum()) / (N + 1)
    r1 = (k[lab].sum() / n[lab].sum(), k[~lab].sum() / n[~lab].sum())
    ends, prev, pg = [], [], []
    for f in pages:
        if meta[f][0] != "S":
            continue
        for l in lines[f]:
            ends.append(l[-1].endswith("m"))
            prev.append(bool(RX.search(l[-2])))
            pg.append(f)
    ends, prev, pg = map(np.array, (ends, prev, pg))
    stat2 = lambda e: prev[e].mean() - prev[~e].mean()
    obs2 = stat2(ends)
    groups = [np.where(pg == p)[0] for p in np.unique(pg)]
    null2 = np.empty(N)
    for j in range(N):
        e = ends.copy()
        for g in groups:
            e[g] = e[rng.permutation(g)]
        null2[j] = stat2(e)
    p2 = (1 + (null2 >= obs2).sum()) / (N + 1)
    ps = sorted([(p1, 1), (p2, 2)])
    holm, run = {}, 0
    for r, (p, t) in enumerate(ps):
        run = max(run, min(1, p * (2 - r)))
        holm[t] = run
    yn = lambda t: "yes" if holm[t] < 0.05 else "no"
    top = Counter(l[-1] for f in pages if meta[f][0] == "S" for l in lines[f] if l[-1].endswith("m")).most_common(6)
    out = ["# Are the line-final \"m\" words units of measure?", "", "Pre-registration: `analyses/line_end_units_prereg.md`.", "",
           "| Test | Observed | Comparison | p | Holm p | Pass |", "|---|---|---|---|---|---|",
           f"| 1. Lines ending in an m-word: recipes vs other B | {r1[0]:.3f} | {r1[1]:.3f} | {p1:.4f} | {holm[1]:.4f} | {yn(1)} |",
           f"| 2. i-stroke word just before a final m-word (recipes) | {prev[ends].mean():.3f} | {prev[~ends].mean():.3f} (lines not ending in m) | {p2:.4f} | {holm[2]:.4f} | {yn(2)} |",
           "", f"**Decision: test 1 {'SUPPORTED' if holm[1] < 0.05 else 'not supported'}; test 2 {'SUPPORTED' if holm[2] < 0.05 else 'not supported'}**",
           "", f"Recipe lines: {len(ends)} ({ends.sum()} end in an m-word). Most common final m-words: " +
           ", ".join(f"`{w}` ({c})" for w, c in top)]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "line_end_units_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
