#!/usr/bin/env python3
"""Fingerprint comparison, round 2 (analyses/fingerprint2_prereg.md)

    python analyses/fingerprint2_test.py
"""
import random
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import fingerprint_test as F  # noqa: E402

LAT = set("aeiouy")
NEW = [("german_modern_gsd.txt", "German modern", LAT), ("czech_fictree.txt", "Czech modern", LAT),
       ("hebrew_modern_htb.txt", "Hebrew modern", set("אוי")),
       ("hebrew_biblical_ptnk.txt", "Hebrew Biblical", set("אוי")),
       ("arabic_padt.txt", "Arabic modern", set("اويى")),
       ("latin_medieval_aquinas_ittb.txt", "Latin Aquinas (medieval)", LAT),
       ("oldfrench_profiterole.txt", "Old French", LAT),
       ("old_east_slavic_torot.txt", "Old East Slavic", set("аеиоуыѣѧѫꙗіїѹѡъьюя")),
       ("coptic_scriptorium.txt", "Coptic Sahidic", set("ⲁⲉⲏⲓⲟⲩⲱ")),
       ("ancient_greek_proiel.txt", "Ancient Greek", set("αεηιουω"))]
OLD = [("latin_bede.txt", "Latin Bede"), ("latin_caesar.txt", "Latin Caesar"),
       ("latin_isidore_plants.txt", "Latin Isidore"), ("italian_dante.txt", "Italian Dante")]


def words(name):
    t = (ROOT / "Data" / "reference" / name).read_text(encoding="utf-8")
    return [tuple(w) for w in re.findall(r"[^\W\d_]+", t)]


def main():
    rng = random.Random(F.SEED)
    va, vb = F.voynich()
    texts = {}
    F.VOW = LAT
    for f, nm in OLD:
        for meth, ws in F.methods(F.base(f), rng).items():
            texts[f"{nm} | {meth}"] = ws
    texts.update(F.generators(20000, rng))
    n_round1 = len(texts)
    for f, nm, vow in NEW:
        F.VOW = vow
        for meth, ws in F.methods(words(f), rng).items():
            texts[f"{nm} | {meth}"] = ws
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
    top, dtop = rA[0], d(vecs[rA[0]], VA)
    conf = top in rB[:3]
    plain = [k for k in rA if k.endswith("| plain")]
    out = ["# Fingerprint comparison, round 2", "",
           f"Pre-registration: `analyses/fingerprint2_prereg.md`. {len(texts)} candidates "
           f"({n_round1} from round 1). Voynich half A {len(va)} words, half B {len(vb)}.", "",
           f"- Voynich half A vs half B: {d(VA, VB):.2f}",
           f"- Match threshold (95th pct within-text, recomputed): {thr:.2f}",
           f"- Nearest to half A: **{top}** at {dtop:.2f}; nearest to half B: {rB[0]} at {d(vecs[rB[0]], VB):.2f}",
           f"- Confirmed on half B (top 3): **{'YES' if conf else 'NO'}**",
           f"- Close match: **{'YES' if conf and dtop <= thr else 'NO — nearest, but not a match'}**",
           f"- Nearest plain language: {plain[0]} at {d(vecs[plain[0]], VA):.2f}", "",
           "## Plain languages, nearest first", ""]
    out += [f"- {k.split(' |')[0]}: {d(vecs[k], VA):.2f}" for k in plain]
    out += ["", "## Full ranking", "", "| Rank | Candidate | A | B |", "|---|---|---|---|"]
    out += [f"| {i + 1} | {k} | {d(vecs[k], VA):.2f} | {d(vecs[k], VB):.2f} |" for i, k in enumerate(rA)]
    out += ["", "## Fingerprints", "", "| Text | " + " | ".join(F.FEATS) + " |", "|---" * (len(F.FEATS) + 1) + "|"]
    for name, v in [("VOYNICH half A", VA), ("VOYNICH half B", VB)] + [(k, vecs[k]) for k in rA[:10]] + \
            [(k, vecs[k]) for k in plain]:
        out.append(f"| {name} | " + " | ".join(f"{x:.3f}" for x in v) + " |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "fingerprint2_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
