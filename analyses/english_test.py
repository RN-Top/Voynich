#!/usr/bin/env python3
"""Old English charms and Middle English vs the Voynich (analyses/english_prereg.md)

    python analyses/english_test.py
"""
import random
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import chant_test as CT  # noqa: E402
import fingerprint_test as F  # noqa: E402
import fingerprint2_test as G  # noqa: E402
import merge_doubles_test as MD  # noqa: E402

ME = [("middleenglish_lanfrank_surgery.txt", "Middle English Lanfrank (surgery)"),
      ("middleenglish_mandeville_travels.txt", "Middle English Mandeville")]


def main():
    texts = MD.library()
    F.VOW = G.LAT
    rng = random.Random(F.SEED + 7)
    for f, nm in ME:
        for meth, ws in F.methods(G.words(f), rng).items():
            texts[f"{nm} | {meth}"] = ws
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
    d = lambda x, y: float(np.linalg.norm((x - y) / sd))
    wd = [d(np.array(W[i]), np.array(W[j])) for W in within for i in range(len(W)) for j in range(i + 1, len(W))]
    thr = float(np.percentile(wd, 95))
    rA = sorted(vecs, key=lambda k: d(vecs[k], VA))
    mek = [k for k in rA if k.startswith("Middle English")]
    match = [k for k in mek if d(vecs[k], VA) <= thr and d(vecs[k], VB) <= thr]
    out = ["# Old English charms and Middle English vs the Voynich", "", "Pre-registration: `analyses/english_prereg.md`.",
           "", "## Test 1: Middle English fingerprint", "", f"{len(texts)} candidates; threshold {thr:.2f}. "
           f"Nearest overall to half A: {rA[0]} ({d(vecs[rA[0]], VA):.2f}).", "",
           "| Rank | Middle English candidate | A | B |", "|---|---|---|---|"]
    out += [f"| {rA.index(k) + 1} | {k} | {d(vecs[k], VA):.2f} | {d(vecs[k], VB):.2f} |" for k in mek]
    out += ["", f"**Match: {'YES — ' + ', '.join(match) if match else 'NO'}**", ""]
    lines = [l.split() for l in (ROOT / "Data" / "reference" / "oldenglish_metrical_charms.txt").read_text().splitlines()]
    lines = [l for l in lines if len(l) >= 2]
    m = CT.measures(lines, np.random.default_rng(20261218))
    ok = m[0] * 1000 >= 11.8 and m[2] * 1000 >= 35.2
    out += ["## Test 2: Old English Metrical Charms", "",
            "| Text | Back-to-back repeats (per 1,000) | Within-line clustering (× chance) | Back-to-back near-repeats (per 1,000) |",
            "|---|---|---|---|", "| Voynich bath (from chant_report) | 11.8 | 1.58 | 35.2 |",
            f"| Old English charms | {m[0] * 1000:.1f} | {m[1]:.2f} | {m[2] * 1000:.1f} |", "",
            f"**Charm-like echoes: {'YES' if ok else 'NO'}**"]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "english_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
