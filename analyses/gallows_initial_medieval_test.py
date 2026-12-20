#!/usr/bin/env python3
"""Gallows-initial test, medieval names only (analyses/gallows_initial_medieval_prereg.md)

    python analyses/gallows_initial_medieval_test.py
"""
import csv
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from published_ids_test import first_words, EQUIV  # noqa: E402
from gallows_initial_test import ANCHORS, gallows, fits  # noqa: E402

SEED, N = 20261219, 10000


def latin_words():
    ws = set()
    for fn in ("latin_pliny_remedies_20_27.txt", "latin_isidore_plants.txt"):
        ws |= set(re.findall(r"[a-z]+", (ROOT / "Data/reference" / fn).read_text(encoding="utf-8", errors="ignore").lower()))
    return ws


def attested(genus, words):
    stem = genus[:5]
    return any(w.startswith(stem) for w in words)


def main():
    rng = np.random.default_rng(SEED)
    first = first_words()
    words = latin_words()
    rows = list(csv.DictReader(open(ROOT / "Data/reference/published_plant_ids.csv")))
    res, detail, kept = {}, {}, {}
    for k, col in ((1, "sherwood"), (2, "elv_petersen")):
        items = []
        for r in rows:
            f, nm = r["folio"], r[col].strip()
            if f in ANCHORS or not nm or f not in first:
                continue
            g = gallows(first[f])
            gen = EQUIV.get(nm.split()[0].lower(), nm.split()[0].lower())
            if g and attested(gen, words):
                items.append((f, g, gen))
        gs = [g for _, g, _ in items]
        names = np.array([n for _, _, n in items])
        obs = sum(fits(g, n) for g, n in zip(gs, names))
        null = np.array([sum(fits(g, n) for g, n in zip(gs, rng.permutation(names))) for _ in range(N)])
        res[k] = (obs, null.mean(), (1 + (null >= obs).sum()) / (N + 1), len(items))
        detail[k] = [f"{f} {g}→{n}" for f, g, n in items if fits(g, n)]
        kept[k] = sorted({n for _, _, n in items})
    ps = sorted([(res[1][2], 1), (res[2][2], 2)])
    holm, run = {}, 0
    for r, (p, k) in enumerate(ps):
        run = max(run, min(1, p * (2 - r)))
        holm[k] = run
    yn = lambda k: "yes" if holm[k] < 0.05 else "no"
    out = ["# Gallows-initial test, medieval names only", "", "Pre-registration: `analyses/gallows_initial_medieval_prereg.md`.", "",
           "| Test | Pages kept | Fit the rule | Chance | p | Holm p | Pass |", "|---|---|---|---|---|---|---|"]
    for k, nm in ((1, "1. Sherwood's names"), (2, "2. Ethel Voynich / Petersen names")):
        o, m, p, n = res[k]
        out.append(f"| {nm} | {n} | {o} | {m:.2f} | {p:.4f} | {holm[k]:.4f} | {yn(k)} |")
    out += ["", f"**Decision: test 1 {'SUPPORTED' if holm[1] < 0.05 else 'not supported'}; test 2 {'SUPPORTED' if holm[2] < 0.05 else 'not supported'}**", "",
            "Fits (Sherwood): " + ", ".join(detail[1]), "", "Fits (ELV/Petersen): " + ", ".join(detail[2]), "",
            "Genera kept as medieval (Sherwood): " + ", ".join(kept[1])]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "gallows_initial_medieval_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
