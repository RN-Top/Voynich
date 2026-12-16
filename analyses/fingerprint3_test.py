#!/usr/bin/env python3
"""Fingerprint round 3: pharmacy texts (analyses/fingerprint3_prereg.md)

    python analyses/fingerprint3_test.py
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

PHARMA = [("latin_celsus_pharmacy_5_6.txt", "PHARMA Celsus 5-6"),
          ("latin_pliny_remedies_20_27.txt", "PHARMA Pliny remedies"),
          ("latin_apicius_recipes.txt", "PHARMA Apicius recipes")]
ENDS = ["orum", "ibus", "us", "um", "is", "em", "am", "ae"]
PREF = ["prae", "per", "pro", "con"]
V = set("aeiouy")


def abbreviate(w):
    s = "".join(w)
    if s == "et":
        return ("&",)
    out = []
    for i, p in enumerate(PREF):
        if s.startswith(p) and len(s) > len(p) + 1:
            out.append(f"<P{i}>")
            s = s[len(p):]
            break
    tail = None
    for i, e in enumerate(ENDS):
        if s.endswith(e) and len(s) > len(e) + 1:
            tail = f"<E{i}>"
            s = s[:-len(e)]
            break
    for i, g in enumerate(s):
        if g in "mn" and 0 < i < len(s) - 1 and s[i - 1] in V and s[i + 1] not in V:
            out.append("~")
        else:
            out.append(g)
    if tail:
        out.append(tail)
    return tuple(out)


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
    F.VOW = G.LAT
    for f, nm in PHARMA:
        for meth, ws in F.methods(F.base(f), rng).items():
            texts[f"{nm} | {meth}"] = ws
    for f, nm in G.OLD[:3] + [("latin_medieval_aquinas_ittb.txt", "Latin Aquinas (medieval)")] + PHARMA:
        texts[f"{nm} | scribal abbreviation"] = [abbreviate(w) for w in F.base(f)]
    return texts


def main():
    texts = library()
    va, vb = F.voynich()
    vecs, within = {}, []
    for k, ws in texts.items():
        W = [F.feats(w) for w in F.windows(ws)]
        vecs[k] = np.mean(W, axis=0)
        within.append(W)
    VA = np.mean([F.feats(w) for w in F.windows(va)], axis=0)
    VB = np.mean([F.feats(w) for w in F.windows(vb)], axis=0)
    M = np.array(list(vecs.values()) + [VA, VB])
    sd = M.std(axis=0)
    sd[sd == 0] = 1
    d = lambda x, y: float(np.linalg.norm((np.array(x) - np.array(y)) / sd))
    wd = [d(W[i], W[j]) for W in within for i in range(len(W)) for j in range(i + 1, len(W))]
    thr = float(np.percentile(wd, 95))
    rA = sorted(vecs, key=lambda k: d(vecs[k], VA))
    rB = sorted(vecs, key=lambda k: d(vecs[k], VB))
    top = rA[0]
    ph = lambda k: k.startswith("PHARMA")
    closer = ph(top) and top in rB[:3]
    match = closer and d(vecs[top], VA) <= thr
    bp = next(k for k in rA if ph(k))
    bn = next(k for k in rA if not ph(k))
    out = ["# Fingerprint round 3: pharmacy texts", "",
           f"Pre-registration: `analyses/fingerprint3_prereg.md`. {len(texts)} candidates.", "",
           f"- Match threshold: {thr:.2f}",
           f"- Nearest to half A: **{top}** at {d(vecs[top], VA):.2f}; to half B: {rB[0]} at {d(vecs[rB[0]], VB):.2f}",
           f"- Nearest pharmacy candidate: {bp}, rank {rA.index(bp) + 1}, {d(vecs[bp], VA):.2f} (B: {d(vecs[bp], VB):.2f})",
           f"- Nearest non-pharmacy candidate: {bn}, {d(vecs[bn], VA):.2f}",
           f"- Pharmacy closer: **{'YES' if closer else 'NO'}**; match: **{'YES' if match else 'NO'}**", "",
           "## Pharmacy and abbreviation candidates", "", "| Rank | Candidate | A | B |", "|---|---|---|---|"]
    out += [f"| {i + 1} | {k} | {d(vecs[k], VA):.2f} | {d(vecs[k], VB):.2f} |" for i, k in enumerate(rA)
            if ph(k) or "scribal" in k]
    out += ["", "## Top 25 overall", "", "| Rank | Candidate | A | B |", "|---|---|---|---|"]
    out += [f"| {i + 1} | {k} | {d(vecs[k], VA):.2f} | {d(vecs[k], VB):.2f} |" for i, k in enumerate(rA[:25])]
    out += ["", "## Fingerprints", "", "| Text | " + " | ".join(F.FEATS) + " |", "|---" * (len(F.FEATS) + 1) + "|"]
    for name, v in [("VOYNICH half A", VA), ("VOYNICH half B", VB)] + [(k, vecs[k]) for k in rA[:5]] + \
            [(k, vecs[k]) for k in texts if ph(k) and (k.endswith("plain") or "scribal" in k)]:
        out.append(f"| {name} | " + " | ".join(f"{x:.3f}" for x in v) + " |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "fingerprint3_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
