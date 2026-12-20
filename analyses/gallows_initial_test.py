#!/usr/bin/env python3
"""Does the tall first letter match the first sound of the plant's name? (analyses/gallows_initial_prereg.md)

    python analyses/gallows_initial_test.py
"""
import csv
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from published_ids_test import first_words  # noqa: E402

SEED, N = 20261219, 10000
ANCHORS = {"f1v", "f2r", "f9v", "f17v", "f18r"}
RULE = {"p": ("p", "b"), "t": ("t", "d"), "k": ("c", "k", "g", "q"), "f": ("f", "v", "ph")}
G = re.compile(r"^(c?)([ptkf])(h?)")


def gallows(w):
    m = re.match(r"^(cth|ckh|cph|cfh|[ptkf])", w)
    if not m:
        return None
    g = m.group(1)
    return g[1] if len(g) == 3 else g


def fits(g, name):
    return name.startswith(RULE[g])


def main():
    rng = np.random.default_rng(SEED)
    first = first_words()
    rows = list(csv.DictReader(open(ROOT / "Data/reference/published_plant_ids.csv")))
    res, detail = {}, {}
    for k, col in ((1, "sherwood"), (2, "elv_petersen")):
        items = []
        for r in rows:
            f, nm = r["folio"], r[col].strip()
            if f in ANCHORS or not nm or f not in first:
                continue
            g = gallows(first[f])
            if g:
                items.append((f, g, nm.split()[0].lower()))
        gs = [g for _, g, _ in items]
        names = np.array([n for _, _, n in items])
        obs = sum(fits(g, n) for g, n in zip(gs, names))
        null = np.array([sum(fits(g, n) for g, n in zip(gs, rng.permutation(names))) for _ in range(N)])
        res[k] = (obs, null.mean(), (1 + (null >= obs).sum()) / (N + 1), len(items))
        detail[k] = [f"{f} {g}→{n}" for f, g, n in items if fits(g, n)]
    ps = sorted([(res[1][2], 1), (res[2][2], 2)])
    holm, run = {}, 0
    for r, (p, k) in enumerate(ps):
        run = max(run, min(1, p * (2 - r)))
        holm[k] = run
    yn = lambda k: "yes" if holm[k] < 0.05 else "no"
    out = ["# Does the tall first letter match the first sound of the plant's name?", "",
           "Pre-registration: `analyses/gallows_initial_prereg.md`.", "",
           "| Test | Pages | Fit the rule | Chance | p | Holm p | Pass |", "|---|---|---|---|---|---|---|"]
    for k, nm in ((1, "1. Sherwood's names"), (2, "2. Ethel Voynich / Petersen names")):
        o, m, p, n = res[k]
        out.append(f"| {nm} | {n} | {o} | {m:.2f} | {p:.4f} | {holm[k]:.4f} | {yn(k)} |")
    out += ["", f"**Decision: test 1 {'SUPPORTED' if holm[1] < 0.05 else 'not supported'}; test 2 {'SUPPORTED' if holm[2] < 0.05 else 'not supported'}**", "",
            "Fits (Sherwood): " + ", ".join(detail[1]), "", "Fits (ELV/Petersen): " + ", ".join(detail[2])]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "gallows_initial_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
