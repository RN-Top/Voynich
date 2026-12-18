#!/usr/bin/env python3
"""Is the herbal in alphabetical order? (analyses/alphabetical_prereg.md)

    python analyses/alphabetical_test.py
"""
import sys
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import colour_test as C  # noqa: E402
import fingerprint_test as F  # noqa: E402
from parser import ensure_full_corpus  # noqa: E402

SEED, N = 20261218, 10_000
GALLOWS = {"k", "t", "p", "f"}


def main():
    ensure_full_corpus()
    op, _ = C.openings()
    pages = list(op)
    signs = [F.MULTI.findall(op[p]) for p in pages]
    first = [s[0] if s else "" for s in signs]
    strip = [(s[1:] if len(s) > 1 and s[0] in GALLOWS else s) for s in signs]
    first2 = [s[0] if s else "" for s in strip]

    def runs(x):
        return sum(a == b for a, b in zip(x, x[1:]))
    rng = np.random.default_rng(SEED)
    res = []
    for nm, x in [("Same first sign", first), ("Same first sign after a gallows", first2)]:
        obs = runs(x)
        null = np.array([runs(list(np.array(x, dtype=object)[rng.permutation(len(x))])) for _ in range(N)])
        res.append([nm, obs, null.mean(), (np.sum(null >= obs) + 1) / (N + 1), Counter(x).most_common(5)])
    o = sorted(range(2), key=lambda i: res[i][3])
    run = 0
    for k, i in enumerate(o):
        run = max(run, min(1, (2 - k) * res[i][3]))
        res[i].append(run)
    out = ["# Is the Voynich herbal in alphabetical order?", "", "Pre-registration: `analyses/alphabetical_prereg.md`. "
           f"{len(pages)} herbal pages.", "", "| Statistic | Neighbouring pages alike | Shuffled mean | p | p (Holm) | Result |",
           "|---|---|---|---|---|---|"]
    out += [f"| {nm} | {o_} | {m:.1f} | {p:.3g} | {h:.3g} | {'SUPPORTED' if h < 0.01 else 'NOT SUPPORTED'} |"
            for nm, o_, m, p, c, h in res]
    out += ["", "Most common first signs: " + "; ".join(f"{r[0]}: " + ", ".join(f"{a} ({b})" for a, b in r[4]) for r in res)]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "alphabetical_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
