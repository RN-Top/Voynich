#!/usr/bin/env python3
"""Is the one-off head word special to plant pages? (analyses/page_start_control_prereg.md)

    python analyses/page_start_control_test.py
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402
from fingerprint_test import MULTI  # noqa: E402

SEED, N = 20261218, 10000


def read():
    meta, pagewords, first, later = {}, defaultdict(list), {}, []
    prev_end = True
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
        pagewords[f] += ws
        if not loc.startswith("P"):
            continue
        start = m.group(3) == "@" or prev_end
        prev_end = "<$>" in text
        if start and ws and meta.get(f, (None,))[0] not in (None, "H"):
            if f not in first:
                first[f] = ws[0]
            else:
                later.append((f, ws[0]))
    return meta, pagewords, first, later


def main():
    rng = np.random.default_rng(SEED)
    meta, pagewords, first, later = read()
    multi = {f for f, _ in later}
    first = {f: w for f, w in first.items() if f in multi}
    where = defaultdict(set)
    for f, ws in pagewords.items():
        for w in ws:
            where[w].add(f)
    recurs = lambda f, w: bool(where[w] - {f})
    slen = lambda w: len(MULTI.findall(w))
    pool = defaultdict(list)
    for f, w in later:
        pool[(meta[f][1], slen(w))].append(recurs(f, w))
    items = [(f, w) for f, w in first.items() if pool.get((meta[f][1], slen(w)))]
    obs = np.mean([recurs(f, w) for f, w in items])
    arr = {k: np.array(v) for k, v in pool.items()}
    keys = [(meta[f][1], slen(w)) for f, w in items]
    null = np.array([np.mean([arr[k][rng.integers(len(arr[k]))] for k in keys]) for _ in range(N)])
    p = (1 + (null <= obs).sum()) / (N + 1)
    out = ["# Is the one-off head word special to plant pages?", "",
           "Pre-registration: `analyses/page_start_control_prereg.md`.", "",
           f"Non-herbal pages with 2+ paragraphs: {len(items)} page-first words; {len(later)} later openers.", "",
           "| | Recur elsewhere |", "|---|---|",
           f"| Page-first words (non-herbal) | {obs:.3f} |", f"| Matched later openers | {null.mean():.3f} |",
           f"| p (page-first recur less) | {p:.4f} |", "",
           f"| For comparison: herbal head words (name-lead test) | 0.375 vs 0.608, p 0.0001 |", "",
           f"**Decision: {'PAGE-START HABIT (name reading weakens)' if p < 0.05 else 'NOT GENERAL (favours the name reading)'}**",
           "", "## By section (description only)", "", "| Section | Pages | Page-first recur | Later openers recur |",
           "|---|---|---|---|"]
    for s in sorted({meta[f][0] for f, _ in items}):
        a = [recurs(f, w) for f, w in items if meta[f][0] == s]
        b = [recurs(f, w) for f, w in later if meta[f][0] == s]
        out.append(f"| {s} | {len(a)} | {np.mean(a):.3f} | {np.mean(b):.3f} |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "page_start_control_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
