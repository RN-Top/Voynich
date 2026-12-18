#!/usr/bin/env python3
"""Do the bath pages repeat words like chanted texts? (analyses/chant_prereg.md)

    python analyses/chant_test.py
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import bath_open_test as B  # noqa: E402
import fingerprint_test as F  # noqa: E402

SEED, N = 20261218, 1000


def measures(lines, rng):
    pairs = [(a, b) for l in lines for a, b in zip(l, l[1:])]
    m1 = np.mean([a == b for a, b in pairs])
    m3 = np.mean([a != b and F.lev1(tuple(a), tuple(b)) for a, b in pairs])
    R = lambda ls: sum(len(l) - len(set(l)) for l in ls)
    toks = np.array([w for l in lines for w in l], dtype=object)
    cuts = np.cumsum([len(l) for l in lines])[:-1]
    null = [R([list(x) for x in np.split(toks[rng.permutation(len(toks))], cuts)]) for _ in range(N)]
    return m1, R(lines) / np.mean(null), m3


def latin(f):
    ws = ["".join(w) for w in F.base(f)]
    return [ws[i:i + 9] for i in range(0, len(ws) - 8, 9)]


def main():
    rng = np.random.default_rng(SEED)
    texts = {}
    for sec, nm in [("B", "VOYNICH bath"), ("H", "Voynich herbal"), ("S", "Voynich recipe pages")]:
        order, lines = B.lines_by_page(sec)
        texts[nm] = [l for f in order for l in lines[f] if len(l) >= 2]
    for f, nm in [("latin_psalms_vulgate.txt", "RECITED Psalms"), ("latin_hymns.txt", "RECITED hymns"),
                  ("latin_bede.txt", "WRITTEN Bede"), ("latin_apicius_recipes.txt", "WRITTEN Apicius"),
                  ("latin_celsus_pharmacy_5_6.txt", "WRITTEN Celsus 5-6")]:
        texts[nm] = latin(f)
    res = {k: measures(v, rng) for k, v in texts.items()}
    b = res["VOYNICH bath"]
    rec = [res["RECITED Psalms"], res["RECITED hymns"]]
    wri = [res[k] for k in res if k.startswith("WRITTEN")]
    ok = all(b[i] >= min(r[i] for r in rec) and b[i] > max(w[i] for w in wri) for i in (0, 1))
    out = ["# Do the bath pages repeat words like chanted texts?", "", "Pre-registration: `analyses/chant_prereg.md`.", "",
           "| Text | Back-to-back repeats (per 1,000 pairs) | Within-line clustering (× chance) | Back-to-back near-repeats (per 1,000) |",
           "|---|---|---|---|"]
    out += [f"| {k} | {v[0] * 1000:.1f} | {v[1]:.2f} | {v[2] * 1000:.1f} |" for k, v in res.items()]
    out += ["", f"**Decision: {'CHANT-LIKE' if ok else 'NOT SUPPORTED'}**"]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "chant_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
