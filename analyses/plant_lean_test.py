#!/usr/bin/env python3
"""Plant lean vs -dy words (analyses/plant_lean_prereg.md)

    python analyses/plant_lean_test.py
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import image_text_open_test as O  # noqa: E402
from parser import ensure_full_corpus  # noqa: E402

SEED, N = 20261218, 10_000


def main():
    ensure_full_corpus()
    order, text, meta = O.pages_text()
    hdr = {}
    import re
    for line in open(O.CORPUS_PATH, encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            hdr[h.group(1)] = (d.get("L", "?"), d.get("H", "?"))
    codes = {r["page"]: r["lean"] for r in csv.DictReader(open(ROOT / "output" / "plant_lean_codes.csv"))}
    pages = [p for p in codes if codes[p] != "can't tell"]
    dy = np.array([sum(w.endswith("dy") for w in text[p]) / len(text[p]) for p in pages])
    lab = np.array([codes[p] for p in pages])
    strata = defaultdict(list)
    for i, p in enumerate(pages):
        strata[hdr[p]].append(i)
    rng = np.random.default_rng(SEED)

    def t1(l):
        lean = l != "upright"
        return dy[~lean].mean() - dy[lean].mean()

    def t2(l):
        return abs(dy[l == "leans left"].mean() - dy[l == "leans right"].mean())
    o1, o2 = t1(lab), t2(lab)
    n1, n2 = [], []
    for _ in range(N):
        l = lab.copy()
        for idx in strata.values():
            idx = np.array(idx)
            l[idx] = lab[rng.permutation(idx)]
        n1.append(t1(l))
        n2.append(t2(l) if (l == "leans left").any() and (l == "leans right").any() else 0)
    p1 = (np.sum(np.array(n1) >= o1) + 1) / (N + 1)
    p2 = (np.sum(np.array(n2) >= o2) + 1) / (N + 1)
    h = sorted([(p1, 0), (p2, 1)])
    holm, run = [0, 0], 0
    for k, (p, i) in enumerate(h):
        run = max(run, min(1, (2 - k) * p))
        holm[i] = run
    v = lambda q: "SUPPORTED" if q < 0.01 else "NOT SUPPORTED"
    rows = [f"| {p} | {codes[p]} | {hdr[p][0]} | {hdr[p][1]} | {dy[i]:.3f} |" for i, p in enumerate(pages)
            if codes[p] != "upright"]
    out = ["# Plant lean vs -dy words", "", "Pre-registration: `analyses/plant_lean_prereg.md`; codes "
           "`output/plant_lean_codes.csv` (committed before this count).", "",
           f"- Pages: {len(pages)} ({np.sum(lab == 'upright')} upright, {np.sum(lab == 'leans left')} left, "
           f"{np.sum(lab == 'leans right')} right); mean -dy share upright {dy[lab == 'upright'].mean():.3f}, "
           f"leaning {dy[lab != 'upright'].mean():.3f}", "",
           "| Test | Observed | p | p (Holm) | Result |", "|---|---|---|---|---|",
           f"| 1 Fewer -dy on leaning plants (within scribe) | {o1:+.3f} | {p1:.3g} | {holm[0]:.3g} | {v(holm[0])} |",
           f"| 2 Left vs right differ | {o2:.3f} | {p2:.3g} | {holm[1]:.3g} | {v(holm[1])} |", "",
           "## Leaning pages", "", "| Page | Lean | Dialect | Scribe | -dy share |", "|---|---|---|---|---|"] + rows
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "plant_lean_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
