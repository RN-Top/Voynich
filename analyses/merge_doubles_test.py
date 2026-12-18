#!/usr/bin/env python3
"""Merge side-by-side near-copies (analyses/merge_doubles_prereg.md)

    python analyses/merge_doubles_test.py
"""
import random
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import fingerprint_test as F  # noqa: E402
import fingerprint2_test as G  # noqa: E402
from plant_star_test import words_of  # noqa: E402

KEEP = [0, 1, 2, 3, 4, 5, 6, 9, 10]  # all fingerprint measures except exact (7) and near (8) repeats


def voynich_lines():
    a, b, order = [], [], []
    for line in open(F.CORPUS, encoding="utf-8", errors="ignore"):
        m = re.match(r"<(f[^.>]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if not m or not m.group(3).startswith("P"):
            continue
        f = m.group(1)
        if f not in order:
            order.append(f)
        ws = [tuple(F.MULTI.findall(w)) for w in words_of(m.group(4))]
        (a if order.index(f) % 2 == 0 else b).append(ws)
    return a, b


def merge(lines, near):
    out = []
    for ws in lines:
        prev = None
        for w in ws:
            if prev is not None and (w == prev or (near and F.lev1(w, prev))):
                prev = w
                continue
            out.append(w)
            prev = w
    return out


def library():
    rng = random.Random(F.SEED)
    texts = {}
    F.VOW = G.LAT
    for f, nm in G.OLD:
        for meth, ws in F.methods(F.base(f), rng).items():
            texts[f"{nm} | {meth}"] = ws
    texts.update(F.generators(20000, rng))
    for f, nm, vow in G.NEW:
        F.VOW = vow
        for meth, ws in F.methods(G.words(f), rng).items():
            texts[f"{nm} | {meth}"] = ws
    return texts


def vec(ws):
    return np.mean([F.feats(w) for w in F.windows(ws)], axis=0)[KEEP]


def main():
    la, lb = voynich_lines()
    V = {}
    for half, lines in [("A", la), ("B", lb)]:
        V[f"{half} original"] = vec([w for l in lines for w in l])
        V[f"{half} merge A"] = vec(merge(lines, False))
        V[f"{half} merge B"] = vec(merge(lines, True))
    lib = {k: vec(ws) for k, ws in library().items()}
    M = np.array(list(lib.values()) + list(V.values()))
    sd = M.std(axis=0)
    sd[sd == 0] = 1
    d = lambda x, y: float(np.linalg.norm((x - y) / sd))
    plain = [k for k in lib if k.endswith("| plain")]
    out = ["# Merging side-by-side near-copies", "", "Pre-registration: `analyses/merge_doubles_prereg.md`. "
           "Distances use 9 fingerprint measures (side-by-side repeat counts left out).", "",
           "| Voynich | Nearest plain language | Distance | Nearest of all 157 | Distance |", "|---|---|---|---|---|"]
    res = {}
    for k, v in V.items():
        np_ = min(plain, key=lambda p: d(v, lib[p]))
        na = min(lib, key=lambda p: d(v, lib[p]))
        res[k] = d(v, lib[np_])
        out.append(f"| {k} | {np_.split(' |')[0]} | {res[k]:.2f} | {na} | {d(v, lib[na]):.2f} |")
    drops = {h: 1 - res[f"{h} merge B"] / res[f"{h} original"] for h in "AB"}
    ok = all(x >= 0.10 for x in drops.values())
    out += ["", f"- Drop in distance to nearest plain language under merge B: half A {drops['A']:.0%}, half B "
            f"{drops['B']:.0%}", f"- Decision: **{'CLOSER TO LANGUAGE' if ok else 'NOT SUPPORTED'}**"]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "merge_doubles_report.md").write_text(rep, encoding="utf-8")
    print(rep)
    tot = sum(len(l) for l in la + lb)
    print("words removed: A", tot - len(merge(la + lb, False)), "B", tot - len(merge(la + lb, True)), "of", tot)


if __name__ == "__main__":
    main()
