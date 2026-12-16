#!/usr/bin/env python3
"""Replication of the Czech verbose-cipher result (analyses/verbose_replication_prereg.md)

    python analyses/verbose_replication_test.py
"""
import random
import sys
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import fingerprint_test as F  # noqa: E402
import fingerprint2_test as G  # noqa: E402
import fingerprint3_test as H  # noqa: E402
import verbose_test as VT  # noqa: E402

CZECH = [("czech_old_1440_lupac_nt.txt", "Old Czech Lupac NT 1440"),
         ("czech_old_1488_prague_bible.txt", "Old Czech Prague Bible 1488"),
         ("czech_old_bj441iv.txt", "Old Czech BJ 441 IV"),
         ("czech_cac.txt", "Czech CAC"), ("czech_cltt_legal.txt", "Czech CLTT legal")]
FRESH = [("slovak_snk.txt", "Slovak"), ("polish_pdb.txt", "Polish"), ("croatian_set.txt", "Croatian"),
         ("slovenian_ssj.txt", "Slovenian"), ("spanish_ancora.txt", "Spanish"),
         ("portuguese_bosque.txt", "Portuguese"), ("catalan_ancora.txt", "Catalan"),
         ("romanian_rrt.txt", "Romanian"), ("dutch_alpino.txt", "Dutch"), ("english_ewt.txt", "English"),
         ("finnish_tdt.txt", "Finnish"), ("hungarian_szeged.txt", "Hungarian"), ("turkish_imst.txt", "Turkish"),
         ("latvian_lvtb.txt", "Latvian"), ("lithuanian_alksnis.txt", "Lithuanian")]
OLDCZ = [("czech_fictree.txt", "Czech FicTree (round 1 text)")]


def main():
    va, vb = F.voynich()
    gr = VT.groups(vb)  # reversed: groups from half B
    texts = H.library()
    rng = random.Random(F.SEED)
    tag = {}
    for group, lst in [("czech", CZECH), ("fresh", FRESH), ("old", OLDCZ)]:
        for f, nm in lst:
            ws = G.words(f)
            nv = [w[:1] + tuple(c for c in w[1:] if c not in G.LAT) for w in ws]
            k = f"CIPHER C | {nm}"
            texts[k] = VT.cipher(nv, gr, True)
            tag[k] = group
            lc = Counter(c for w in nv for c in w)
            L, P = list(lc), np.array(list(lc.values()), float) / sum(lc.values())
            nr = np.random.default_rng(rng.randrange(1 << 30))
            texts[f"CONTROL | {nm}"] = VT.cipher([tuple(nr.choice(L, len(w), p=P)) for w in nv], gr, True)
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
    inside = lambda g: [k for k in tag if tag[k] == g and d(vecs[k], VA) <= thr]
    cz, fr = inside("czech"), inside("fresh")
    rep1 = len(cz) >= 3
    spec = rep1 and len(cz) / 5 > len(fr) / 15
    out = ["# Replication of the Czech verbose-cipher result", "",
           "Pre-registration: `analyses/verbose_replication_prereg.md`. Groups from half B, judged on half A. "
           f"{len(texts)} candidates.", "",
           f"- Match threshold: {thr:.2f}",
           f"- New Czech texts within threshold: **{len(cz)} of 5** → Czech replicates: **{'YES' if rep1 else 'NO'}**",
           f"- Fresh languages within threshold: **{len(fr)} of 15**",
           f"- Czech-specific: **{'YES' if spec else 'NO'}**", "",
           "## Cipher C texts, nearest first (distance to half A; rank among all candidates)", "",
           "| Rank | Text | Group | A | B | Its control (A) |", "|---|---|---|---|---|---|"]
    for k in rA:
        if k in tag:
            nm = k.split(" | ")[1]
            out.append(f"| {rA.index(k) + 1} | {nm} | {tag[k]} | {d(vecs[k], VA):.2f} | {d(vecs[k], VB):.2f} | "
                       f"{d(vecs['CONTROL | ' + nm], VA):.2f} |")
    out += ["", "## Top 10 overall", ""] + [f"{i + 1}. {k} — {d(vecs[k], VA):.2f}" for i, k in enumerate(rA[:10])]
    out += ["", "## Fingerprints", "", "| Text | " + " | ".join(F.FEATS) + " |", "|---" * (len(F.FEATS) + 1) + "|"]
    for name, v in [("VOYNICH half A", VA)] + [(k, vecs[k]) for k in rA if k in tag][:6]:
        out.append(f"| {name} | " + " | ".join(f"{x:.3f}" for x in v) + " |")
    r = "\n".join(out) + "\n"
    (ROOT / "output" / "verbose_replication_report.md").write_text(r, encoding="utf-8")
    print(r)


if __name__ == "__main__":
    main()
