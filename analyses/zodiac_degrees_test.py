#!/usr/bin/env python3
"""Are the zodiac figures numbered degrees? (analyses/zodiac_degrees_prereg.md)

    python analyses/zodiac_degrees_test.py
"""
import itertools
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of, chunks, RARE_TYPES  # noqa: E402

SEED, N = 20261218, 1000
SIGNS = {"f70v2": "Pisces", "f72r3": "Cancer", "f72v3": "Leo", "f72v2": "Virgo", "f72v1": "Libra",
         "f73r": "Scorpio", "f73v": "Sagittarius"}


def main():
    types, lab = set(), defaultdict(list)
    for line in open(ROOT / "Data" / "Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        m = re.match(r"<(f[^.>]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if not m:
            continue
        ws = words_of(m.group(4))
        types.update(ws)
        if m.group(1) in SIGNS and m.group(3).startswith("Lz"):
            lab[m.group(1)].append(" ".join(ws))
    freq = defaultdict(int)
    for w in types:
        for c in chunks(w):
            freq[c] += 1

    def rare(label):
        return {c for w in label.split() for c in chunks(w) if freq[c] < RARE_TYPES}
    signs = list(SIGNS)
    R = {f: [rare(x) for x in lab[f]] for f in signs}
    L = {f: lab[f] for f in signs}
    assert all(len(L[f]) == 30 for f in signs)

    def match(a, b, i, j):
        return L[a][i] == L[b][j] or bool(R[a][i] & R[b][j])
    M = {(a, b): np.array([[match(a, b, i, j) for j in range(30)] for i in range(30)]) for a, b in
         itertools.combinations(signs, 2)}

    def S(order):
        tot = 0
        for (a, b), m in M.items():
            pa, pb = order[a], order[b]
            mm = m[np.ix_(pa, pb)]
            tot += max(sum(mm[i, (i + k) % 30] for i in range(30)) for k in range(30))
        return tot
    ident = {f: np.arange(30) for f in signs}
    obs = S(ident)
    rng = np.random.default_rng(SEED)
    null = np.array([S({f: rng.permutation(30) for f in signs}) for _ in range(N)])
    p = (np.sum(null >= obs) + 1) / (N + 1)
    any_pairs = int(sum(m.sum() for m in M.values()))
    out = ["# Are the zodiac figures numbered degrees?", "", "Pre-registration: `analyses/zodiac_degrees_prereg.md`.", "",
           "Labels per sign (ZL3b Lz): Pisces, Cancer, Leo, Virgo, Libra, Scorpio, Sagittarius 30 each; Gemini 29; "
           "Aries and Taurus 15 + 15 on two pages each.", "",
           f"- Label pairs across signs that share a rare chunk or are identical, at any positions: {any_pairs} of "
           f"{21 * 900}",
           f"- S (best-rotation position matches, summed over 21 sign pairs): **{obs}** vs {null.mean():.1f} shuffled "
           f"(max {null.max()})", f"- p = {p:.3g} → **{'SUPPORTED' if p < 0.01 else 'NOT SUPPORTED'}**"]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "zodiac_degrees_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
