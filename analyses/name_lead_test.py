#!/usr/bin/env python3
"""Following the "name written once" lead (analyses/name_lead_prereg.md)

    python analyses/name_lead_test.py /path/to/Full_voynich.pdf
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import colour_test as C  # noqa: E402
import image_text_open_test as I  # noqa: E402
from picture_twins_test import extra  # noqa: E402
from plant_star_test import words_of  # noqa: E402
from fingerprint_test import MULTI  # noqa: E402

SEED, N = 20261218, 10000
G = re.compile(r"^(cth|ckh|cph|cfh|[ptkf])")


def read():
    meta, pagewords = {}, defaultdict(list)
    plant, later = {}, []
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
        if start and ws and meta.get(f, (None,))[0] == "H":
            if f not in plant:
                plant[f] = ws[0]
            else:
                later.append((f, ws[0]))
    return meta, pagewords, plant, later


def leaf(f):
    return int(re.match(r"f(\d+)", f).group(1))


def main(pdf):
    rng = np.random.default_rng(SEED)
    meta, pagewords, plant, later = read()
    where = defaultdict(set)
    for f, ws in pagewords.items():
        for w in ws:
            where[w].add(f)
    recurs = lambda f, w: bool(where[w] - {f})
    slen = lambda w: len(MULTI.findall(w))
    # Test 1
    pool = defaultdict(list)
    for f, w in later:
        pool[(meta[f][1], slen(w))].append(recurs(f, w))
    items = [(f, w) for f, w in plant.items() if pool.get((meta[f][1], slen(w)))]
    obs1 = np.mean([recurs(f, w) for f, w in items])
    keys = [(meta[f][1], slen(w)) for f, w in items]
    arr = {k: np.array(v) for k, v in pool.items()}
    null1 = np.array([np.mean([arr[k][rng.integers(len(arr[k]))] for k in keys]) for _ in range(N)])
    p1 = (1 + (null1 <= obs1).sum()) / (N + 1)
    by_lang = {L: (np.mean([recurs(f, w) for f, w in items if meta[f][1] == L]),
                   sum(meta[f][1] == L for f, w in items)) for L in ("A", "B")}
    # Test 2
    nums = C.image_numbers()
    hp = [f for f in sorted(nums, key=nums.get) if meta.get(f, (None,))[0] == "H"]
    X = []
    for f in hp:
        im = I.load(pdf, nums[f])
        X.append(list(I.img_features(im)) + extra(im))
    X = np.array(X, float)
    X = (X - X.mean(0)) / np.where(X.std(0) > 0, X.std(0), 1)
    D = np.linalg.norm(X[:, None] - X[None], axis=2)
    idx = {f: i for i, f in enumerate(hp)}
    pairs = []
    for x in hp:
        if x not in plant:
            continue
        forms = {plant[x], G.sub("", plant[x])}
        for y in hp:
            if y == x or abs(leaf(x) - leaf(y)) <= 1 or meta[x][1] != meta[y][1]:
                continue
            if forms & set(pagewords[y]):
                pairs.append((x, y))
    obs2 = np.mean([D[idx[x], idx[y]] for x, y in pairs])
    cand = {x: [idx[y] for y in hp if y != x and abs(leaf(x) - leaf(y)) > 1 and meta[x][1] == meta[y][1]]
            for x in {p[0] for p in pairs}}
    null2 = np.array([np.mean([D[idx[x], cand[x][rng.integers(len(cand[x]))]] for x, _ in pairs]) for _ in range(N)])
    p2 = (1 + (null2 <= obs2).sum()) / (N + 1)
    ps = sorted([(p1, 1), (p2, 2)])
    holm, run = {}, 0
    for r, (p, k) in enumerate(ps):
        run = max(run, min(1, p * (2 - r)))
        holm[k] = run
    ok = min(holm.values()) < 0.05
    out = ["# Following the \"name written once\" lead", "", "Pre-registration: `analyses/name_lead_prereg.md`.", "",
           "| Test | Observed | Chance | p | Holm p | Pass |", "|---|---|---|---|---|---|",
           f"| 1. Plant words recur elsewhere (share) | {obs1:.3f} | {null1.mean():.3f} | {p1:.4f} | {holm[1]:.4f} | {'yes' if holm[1] < 0.05 else 'no'} |",
           f"| 2. Word → look-alike plant (picture distance) | {obs2:.2f} | {null2.mean():.2f} | {p2:.4f} | {holm[2]:.4f} | {'yes' if holm[2] < 0.05 else 'no'} |",
           "", f"**Decision: {'SUPPORTED' if ok else 'NOT SUPPORTED'}**", "",
           f"Test 1 used {len(items)} plant words and {len(later)} later openers.",
           f"Recurrence of plant words by language: A {by_lang['A'][0]:.3f} (n={by_lang['A'][1]}), "
           f"B {by_lang['B'][0]:.3f} (n={by_lang['B'][1]}).",
           f"Test 2 used {len(pairs)} word-linked page pairs from {len({p[0] for p in pairs})} plant pages.", "",
           "Closest word-linked pairs (page → page, word, distance): " +
           ", ".join(f"{x}→{y} `{plant[x]}` {D[idx[x], idx[y]]:.1f}"
                     for x, y in sorted(pairs, key=lambda p: D[idx[p[0]], idx[p[1]]])[:8])]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "name_lead_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main(sys.argv[1])
