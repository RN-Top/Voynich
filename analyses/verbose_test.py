#!/usr/bin/env python3
"""Voynich-shaped verbose ciphers (analyses/verbose_prereg.md)

    python analyses/verbose_test.py
"""
import random
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import fingerprint_test as F  # noqa: E402
import fingerprint2_test as G  # noqa: E402
import fingerprint3_test as H  # noqa: E402

GROUPS = ("qo cth ckh cph cfh ch sh eee ee aiiin aiin ain aiir air iin ir ar al am or ol dy ey "
          "d k t p f l r s y o a e m n i q c h g x v").split()
GRX = re.compile("|".join(sorted(GROUPS, key=len, reverse=True)) + "|.")
PLAIN = [("latin_bede.txt", "Latin Bede", G.LAT, F.base), ("latin_caesar.txt", "Latin Caesar", G.LAT, F.base),
         ("latin_medieval_aquinas_ittb.txt", "Latin Aquinas", G.LAT, G.words),
         ("latin_celsus_pharmacy_5_6.txt", "Celsus 5-6", G.LAT, F.base),
         ("italian_dante.txt", "Italian Dante", G.LAT, F.base),
         ("german_modern_gsd.txt", "German", G.LAT, G.words), ("czech_fictree.txt", "Czech", G.LAT, G.words),
         ("hebrew_biblical_ptnk.txt", "Hebrew Biblical", set("אוי"), G.words),
         ("arabic_padt.txt", "Arabic", set("اويى"), G.words),
         ("ancient_greek_proiel.txt", "Ancient Greek", set("αεηιουω"), G.words)]


def groups(va):
    allc, st, mid, en = Counter(), Counter(), Counter(), Counter()
    for w in va:
        g = GRX.findall("".join(w))
        allc.update(g)
        if g:
            st[g[0]] += 1
            en[g[-1]] += 1
            mid.update(g[1:-1])
    rank = lambda c: [k for k, _ in c.most_common()]
    return rank(allc), rank(st), rank(mid) or rank(allc), rank(en)


def expand(g):
    return tuple(F.MULTI.findall(g))


def cipher(ws, gr, positional):
    allg, st, mid, en = gr
    freq = [l for l, _ in Counter(c for w in ws for c in w).most_common()]
    r = {l: i for i, l in enumerate(freq)}
    pick = lambda lst, l: lst[r[l] % len(lst)]
    out = []
    for w in ws:
        if not positional:
            out.append(tuple(s for l in w for s in expand(pick(allg, l))))
            continue
        seq = []
        for i, l in enumerate(w):
            lst = st if i == 0 else en if i == len(w) - 1 else mid
            seq += expand(pick(lst, l))
        out.append(tuple(seq))
    return out


def main():
    va, vb = F.voynich()
    gr = groups(va)
    texts = H.library()
    rng = random.Random(F.SEED)
    ver = {}
    for f, nm, vow, rd in PLAIN:
        ws = rd(f)
        ver[f"VERBOSE A | {nm}"] = cipher(ws, gr, False)
        ver[f"VERBOSE B positional | {nm}"] = cipher(ws, gr, True)
        nv = [w[:1] + tuple(c for c in w[1:] if c not in vow) for w in ws]
        ver[f"VERBOSE C positional+vowels dropped | {nm}"] = cipher(nv, gr, True)
        lc = Counter(c for w in ws for c in w)
        L, P = list(lc), np.array(list(lc.values()), float) / sum(lc.values())
        nr = np.random.default_rng(rng.randrange(1 << 30))
        gib = [tuple(nr.choice(L, len(w), p=P)) for w in ws]
        ver[f"CONTROL no-language B | {nm}"] = cipher(gib, gr, True)
    texts.update(ver)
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
    vk = [k for k in rA if k.startswith("VERBOSE")]
    best = vk[0]
    ctrl = "CONTROL no-language B | " + best.split(" | ")[1]
    dB, dC = d(vecs[best], VB), d(vecs[ctrl], VB)
    sup = dB <= thr and dB < dC
    out = ["# Voynich-shaped verbose ciphers", "",
           f"Pre-registration: `analyses/verbose_prereg.md`. {len(texts)} candidates in all.", "",
           f"- Match threshold: {thr:.2f}",
           f"- Chosen on half A: **{best}** ({d(vecs[best], VA):.2f}, rank {rA.index(best) + 1} of {len(rA)})",
           f"- On half B: {dB:.2f} (rank {rB.index(best) + 1}); its no-language control: {dC:.2f}",
           f"- Decision: **{'SUPPORTED' if sup else 'NOT SUPPORTED'}**", "",
           "## All verbose and control candidates", "", "| Rank A | Candidate | A | B |", "|---|---|---|---|"]
    out += [f"| {rA.index(k) + 1} | {k} | {d(vecs[k], VA):.2f} | {d(vecs[k], VB):.2f} |" for k in rA
            if k.startswith(("VERBOSE", "CONTROL"))]
    out += ["", "## Top 15 overall", ""] + [f"{i + 1}. {k} — {d(vecs[k], VA):.2f}" for i, k in enumerate(rA[:15])]
    out += ["", "## Fingerprints", "", "| Text | " + " | ".join(F.FEATS) + " |", "|---" * (len(F.FEATS) + 1) + "|"]
    for name, v in [("VOYNICH half A", VA), ("VOYNICH half B", VB)] + [(k, vecs[k]) for k in vk[:5]] + [(ctrl, vecs[ctrl])]:
        out.append(f"| {name} | " + " | ".join(f"{x:.3f}" for x in v) + " |")
    out += ["", "Sample of the chosen cipher's output: " + " ".join("".join(w) for w in ver[best][100:115])]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "verbose_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
