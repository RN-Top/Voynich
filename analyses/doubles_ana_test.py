#!/usr/bin/env python3
"""Is there a double-letter word for "equal parts"? (analyses/doubles_ana_prereg.md)

    python analyses/doubles_ana_test.py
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
DOUBLES = ["ee", "oo", "ss", "ll", "dd"]


def main():
    rng = np.random.default_rng(SEED)
    meta, tot, hit, lines = {}, Counter(), defaultdict(Counter), []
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
        ws = words_of(m.group(4))
        if meta[f][0] == "S":
            lines.append(ws)
        for w in ws:
            tot[f] += 1
            for d in DOUBLES:
                hit[d][f] += d in w
    pages = [f for f in tot if meta[f][1] == "B" and tot[f] > 0]
    t = np.array([tot[f] for f in pages])
    lab = np.array([meta[f][0] == "S" for f in pages])
    perms = [rng.permutation(lab) for _ in range(N)]
    res = {}
    for d in DOUBLES:
        h = np.array([hit[d][f] for f in pages])
        stat = lambda m: h[m].sum() / t[m].sum() - h[~m].sum() / t[~m].sum()
        obs = stat(lab)
        null = np.array([stat(p) for p in perms])
        res[d] = (h[lab].sum() / t[lab].sum(), h[~lab].sum() / t[~lab].sum(), (1 + (null >= obs).sum()) / (N + 1), h.sum())
    order = sorted(res, key=lambda k: res[k][2])
    holm, run = {}, 0
    for r, k in enumerate(order):
        run = max(run, min(1, res[k][2] * (len(DOUBLES) - r)))
        holm[k] = run
    out = ["# Is there a double-letter word for \"equal parts\"?", "", "Pre-registration: `analyses/doubles_ana_prereg.md`.", "",
           "| Double | Words with it (B pages) | Recipe pages | Other B pages | p | Holm p | Pass |", "|---|---|---|---|---|---|---|"]
    for d in DOUBLES:
        a, b, p, n = res[d]
        out.append(f"| `{d}` | {n} | {a:.4f} | {b:.4f} | {p:.4f} | {holm[d]:.4f} | {'yes' if holm[d] < 0.05 else 'no'} |")
    passed = [d for d in DOUBLES if holm[d] < 0.05]
    out += ["", f"**Decision: {'passes: ' + ', '.join(passed) if passed else 'NO DOUBLE PASSES'}**"]
    for d in passed:
        pos = Counter()
        for ws in lines:
            for i, w in enumerate(ws):
                if d in w:
                    pos["start" if i == 0 else "end" if i == len(ws) - 1 else "middle"] += 1
        n = sum(pos.values())
        top = Counter(w for ws in lines for w in ws if d in w).most_common(8)
        out += ["", f"`{d}` in recipe lines: start {pos['start'] / n:.2f}, middle {pos['middle'] / n:.2f}, end {pos['end'] / n:.2f}. "
                "Most common words: " + ", ".join(f"`{w}` ({c})" for w, c in top)]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "doubles_ana_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
