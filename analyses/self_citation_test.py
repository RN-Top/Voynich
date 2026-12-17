#!/usr/bin/env python3
"""Self-citation locality test (analyses/self_citation_prereg.md)

    python analyses/self_citation_test.py
"""
import random
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import fingerprint_test as F  # noqa: E402
import fingerprint2_test as G  # noqa: E402
import verbose_test as VT  # noqa: E402
import word_parts_tokens_test as WT  # noqa: E402

SEED, NTOK, NFAR = 20261218, 20000, 200_000


def locality(ws, rng):
    ws = list(ws[:NTOK])
    n = len(ws)
    near = exact_n = tot_n = 0
    for i in range(n):
        for d in range(1, 11):
            if i + d < n:
                a, b = ws[i], ws[i + d]
                tot_n += 1
                if a == b:
                    exact_n += 1
                elif F.lev1(a, b):
                    near += 1
    i = rng.integers(0, n - 200, NFAR)
    d = rng.integers(200, 1001, NFAR)
    ok = i + d < n
    far = exact_f = 0
    for a, b in zip(i[ok], (i + d)[ok]):
        x, y = ws[a], ws[b]
        if x == y:
            exact_f += 1
        elif F.lev1(x, y):
            far += 1
    nf = ok.sum()
    R = (near / tot_n) / max(far / nf, 1e-9)
    R0 = (exact_n / tot_n) / max(exact_f / nf, 1e-9)
    return R, R0


def main():
    rng = np.random.default_rng(SEED)
    vs = WT.voynich_split()
    V = {k: locality(vs[k], rng) for k in ["Currier A", "Currier B"]}
    langs = {f.stem: locality(G.words(f.name), rng) for f in sorted((ROOT / "Data" / "reference").glob("*.txt"))}
    va, vb = F.voynich()
    gr = VT.groups(va + vb)
    prng = random.Random(SEED)
    sysm = {}
    for f, nm in [("latin_bede.txt", "Latin Bede"), ("italian_dante.txt", "Italian Dante")]:
        F.VOW = G.LAT
        sysm[f"{nm} | verbose 2-sign"] = locality(F.methods(F.base(f), prng)["verbose 2-sign"], rng)
        nv = [w[:1] + tuple(c for c in w[1:] if c not in G.LAT) for w in F.base(f)]
        sysm[f"{nm} | positional verbose (cipher C)"] = locality(VT.cipher(nv, gr, True), rng)
    gens = [locality(F.generators(NTOK, random.Random(SEED + k))["GEN self-citation"], rng) for k in range(5)]
    lo_l, hi_l = min(v[0] for v in langs.values()), max(v[0] for v in langs.values())
    lo_g = min(g[0] for g in gens)

    def verdict(r):
        if r > hi_l and r >= lo_g:
            return "SELF-CITATION-LIKE"
        if lo_l <= r <= hi_l:
            return "LANGUAGE-LIKE"
        if r > hi_l:
            return "IN BETWEEN"
        return "BELOW EVERY LANGUAGE"
    out = ["# Is the Voynich text copying itself?", "", "Pre-registration: `analyses/self_citation_prereg.md`. "
           "R = how much more often near-copies (one sign apart) sit 1–10 words apart than 200–1,000 apart.", "",
           f"- Plain languages ({len(langs)}): R from {lo_l:.2f} to **{hi_l:.2f}**",
           f"- Self-citation generator, 5 runs: R from **{lo_g:.2f}** to {max(g[0] for g in gens):.2f}", ""]
    out += [f"- Voynich {k}: **R = {v[0]:.2f}** (exact repeats {v[1]:.2f}) → **{verdict(v[0])}**" for k, v in V.items()]
    out += ["", "## All texts (R; exact-repeat ratio)", "", "| Text | R near-copies | R exact repeats |", "|---|---|---|"]
    allr = {**{f"VOYNICH {k}": v for k, v in V.items()}, **langs, **sysm,
            **{f"GEN self-citation run {k + 1}": g for k, g in enumerate(gens)}}
    out += [f"| {k} | {v[0]:.2f} | {v[1]:.2f} |" for k, v in sorted(allr.items(), key=lambda x: -x[1][0])]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "self_citation_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
