#!/usr/bin/env python3
"""Do the parts of a word depend on each other? (analyses/word_parts_prereg.md)

    python analyses/word_parts_test.py
"""
import random
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import fingerprint_test as F  # noqa: E402
import fingerprint2_test as G  # noqa: E402

SEED, NTYPES, NSUB, NSHUF = 20261217, 3000, 20, 200


def H(x):
    _, c = np.unique(x, return_counts=True)
    p = c / c.sum()
    return -np.sum(p * np.log2(p))


def MI(b, e, nb, ne):
    j = np.bincount(b * ne + e, minlength=nb * ne).reshape(nb, ne)
    n = j.sum()
    pb, pe = j.sum(1) / n, j.sum(0) / n
    nz = j > 0
    pj = j[nz] / n
    return np.sum(pj * np.log2(pj / np.outer(pb, pe)[nz]))


def excess(types, rng):
    bs = [t[:2] for t in types]
    es = [t[-2:] for t in types]
    ub, ue = {x: i for i, x in enumerate(set(bs))}, {x: i for i, x in enumerate(set(es))}
    b = np.array([ub[x] for x in bs])
    e = np.array([ue[x] for x in es])
    L = np.array([len(t) for t in types])
    obs = MI(b, e, len(ub), len(ue))
    groups = [np.where(L == l)[0] for l in set(L)]
    sh = []
    for _ in range(NSHUF):
        e2 = e.copy()
        for g in groups:
            e2[g] = e[rng.permutation(g)]
        sh.append(MI(b, e2, len(ub), len(ue)))
    return (obs - np.mean(sh)) / min(H(b), H(e))


def measure(alltypes, rng):
    alltypes = sorted(alltypes)
    vals = [excess(random.Random(int(rng.integers(1 << 30))).sample(alltypes, NTYPES), rng) for _ in range(NSUB)]
    return float(np.mean(vals))


def types4(ws):
    return {tuple(w) for w in ws if len(w) >= 4}


def voynich_parts_generator(vtypes, rng):
    vt = sorted(vtypes)
    out = set()
    while len(out) < NTYPES:
        a, m, c = (vt[i] for i in rng.integers(len(vt), size=3))
        out.add(a[:2] + m[2:-2] + c[-2:])
    return out


def main():
    rng = np.random.default_rng(SEED)
    va, vb = F.voynich()
    res = {"VOYNICH half A": measure(types4(va), rng), "VOYNICH half B": measure(types4(vb), rng)}
    for f in sorted((ROOT / "Data" / "reference").glob("*.txt")):
        t = types4(G.words(f.name))
        if len(t) >= NTYPES:
            res[f.stem] = measure(t, rng)
    vall = types4(va) | types4(vb)
    gen = [excess(sorted(voynich_parts_generator(vall, rng)), rng) for _ in range(NSUB)]
    sc = types4(F.generators(60000, random.Random(SEED))["GEN self-citation"])
    res["GEN self-citation"] = measure(sc, rng) if len(sc) >= NTYPES else float("nan")
    langs = {k: v for k, v in res.items() if not k.startswith(("VOYNICH", "GEN"))}
    lo, hi = min(langs.values()), max(gen)
    def verdict(x):
        return "LANGUAGE-LIKE" if x >= lo else "TABLE-LIKE" if x <= hi else "IN BETWEEN"
    vA, vB = verdict(res["VOYNICH half A"]), verdict(res["VOYNICH half B"])
    out = ["# Do the parts of a word depend on each other?", "",
           "Pre-registration: `analyses/word_parts_prereg.md`. Excess dependence between the first 2 and last 2 "
           f"signs of word types (4+ signs), {NTYPES} types × {NSUB} samples.", "",
           f"- Lowest plain language: {lo:.3f} ({min(langs, key=langs.get)}); highest: {max(langs.values()):.3f}",
           f"- Voynich-parts table generator, 20 runs: mean {np.mean(gen):.3f}, highest {hi:.3f}",
           f"- Voynich half A: **{res['VOYNICH half A']:.3f} → {vA}**",
           f"- Voynich half B: **{res['VOYNICH half B']:.3f} → {vB}**",
           f"- Decision: **{vA if vA == vB else 'HALVES DISAGREE'}**", "", "## Ranking", "",
           "| Text | Excess dependence |", "|---|---|"]
    res["GEN Voynich-parts table (mean of 20)"] = float(np.mean(gen))
    out += [f"| {k} | {v:.3f} |" for k, v in sorted(res.items(), key=lambda x: -x[1])]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "word_parts_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
