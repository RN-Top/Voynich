#!/usr/bin/env python3
"""Zodiac anchors (analyses/zodiac_anchor_prereg.md)

    python analyses/zodiac_anchor_test.py
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of, show  # noqa: E402

CORPUS = ROOT / "Data" / "Zl3b-n.txt"
SIGN = {"f70v2": "Pisces", "f70v1": "Aries", "f71r": "Aries", "f71v": "Taurus", "f72r1": "Taurus",
        "f72r2": "Gemini", "f72r3": "Cancer", "f72v3": "Leo", "f72v2": "Virgo", "f72v1": "Libra",
        "f73r": "Scorpio", "f73v": "Sagittarius"}
SEED, N = 20261216, 10_000


def main():
    zod, rest = [], Counter()
    for line in open(CORPUS, encoding="utf-8", errors="ignore"):
        m = re.match(r"<(f[^.>]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if not m:
            continue
        ws = words_of(m.group(4))
        if m.group(1) in SIGN:
            zod += [(SIGN[m.group(1)], w) for w in ws]
        else:
            rest.update(ws)
    signs = [s for s, _ in zod]
    words = np.array([w for _, w in zod], dtype=object)

    def S(lab):
        per = defaultdict(Counter)
        for s, w in zip(lab, words):
            per[w][s] += 1
        hits = [(w, next(iter(c))) for w, c in per.items()
                if len(c) == 1 and sum(c.values()) >= 2 and rest[w] == 0]
        return len(hits), hits
    obs, hits = S(signs)
    rng = np.random.default_rng(SEED)
    null = np.array([S(rng.permutation(signs))[0] for _ in range(N)])
    p = (np.sum(null >= obs) + 1) / (N + 1)
    cnt = Counter(w for _, w in zod)
    by = defaultdict(list)
    for w, s in hits:
        by[s].append(f"{show(w)} ({cnt[w]}x)")
    out = ["# Zodiac anchors", "", f"Pre-registration: `analyses/zodiac_anchor_prereg.md`. {len(zod)} zodiac words, "
           f"{len(set(words))} types; {N:,} shuffles, seed {SEED}.", "",
           f"- Words repeated within one sign and found nowhere else in the book: **{obs}**",
           f"- Same, with words shuffled among signs: {null.mean():.1f} on average (max {null.max()})",
           f"- p = {p:.3g} → **{'SUPPORTED' if p < 0.01 else 'NOT SUPPORTED'}**", "",
           "## Words by sign (descriptive)", ""]
    for s in dict.fromkeys(SIGN.values()):
        out.append(f"- **{s}**: {', '.join(by[s]) or '—'}")
    r = "\n".join(out) + "\n"
    (ROOT / "output" / "zodiac_anchor_report.md").write_text(r, encoding="utf-8")
    print(r)


if __name__ == "__main__":
    main()
