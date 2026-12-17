#!/usr/bin/env python3
"""Word-part dependence on running text (analyses/word_parts_tokens_prereg.md)

    python analyses/word_parts_tokens_test.py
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
import verbose_test as VT  # noqa: E402
import word_parts_test as W  # noqa: E402
from plant_star_test import words_of  # noqa: E402

SEED, NTOK, NSUB = 20261218, 8000, 10


def voynich_split():
    meta, parts = {}, {"Currier A": [], "Currier B": [], "herbal": [], "non-herbal": []}
    for line in open(F.CORPUS, encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            meta[h.group(1)] = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            continue
        m = re.match(r"<(f[^.>]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if not m or not m.group(3).startswith("P"):
            continue
        d = meta.get(m.group(1), {})
        ws = [tuple(F.MULTI.findall(w)) for w in words_of(m.group(4))]
        if d.get("L") in ("A", "B"):
            parts["Currier " + d["L"]] += ws
        parts["herbal" if d.get("I") == "H" else "non-herbal"] += ws
    return parts


def tok_measure(ws, rng):
    t = [tuple(w) for w in ws if len(w) >= 4]
    vals = []
    for _ in range(NSUB):
        r = random.Random(int(rng.integers(1 << 30)))
        vals.append(W.excess([r.choice(t) for _ in range(NTOK)], rng))
    return float(np.mean(vals))


def main():
    rng = np.random.default_rng(SEED)
    vs = voynich_split()
    va, vb = F.voynich()
    vall = [w for w in va + vb if len(w) >= 4]
    gen = []
    for _ in range(20):
        g = []
        for _ in range(40000):
            a, m, c = (vall[i] for i in rng.integers(len(vall), size=3))
            g.append(a[:2] + m[2:-2] + c[-2:])
        r = random.Random(int(rng.integers(1 << 30)))
        gen.append(W.excess([r.choice(g) for _ in range(NTOK)], rng))
    hi = max(gen)
    langs = {}
    for f in sorted((ROOT / "Data" / "reference").glob("*.txt")):
        ws = G.words(f.name)
        if sum(len(w) >= 4 for w in ws) >= 2000:
            langs[f.stem] = tok_measure(ws, rng)
    lo = min(langs.values())
    V = {k: tok_measure(ws, rng) for k, ws in vs.items()}
    ok = {k: hi < v < lo for k, v in V.items()}
    desc = {}
    prng = random.Random(SEED)
    gr = VT.groups(va + vb)
    for f, nm in [("latin_bede.txt", "Latin Bede"), ("italian_dante.txt", "Italian Dante")]:
        F.VOW = G.LAT
        ms = F.methods(F.base(f), prng)
        for k in ["plain", "vowels dropped", "truncated", "syllables as words", "verbose 2-sign", "letters sorted"]:
            desc[f"{nm} | {k}"] = tok_measure(ms[k], rng)
        nv = [w[:1] + tuple(c for c in w[1:] if c not in G.LAT) for w in F.base(f)]
        desc[f"{nm} | positional verbose (cipher C)"] = tok_measure(VT.cipher(nv, gr, True), rng)
    desc["GEN self-citation"] = tok_measure(F.generators(60000, random.Random(SEED))["GEN self-citation"], rng)
    out = ["# Word-part dependence on running text", "",
           "Pre-registration: `analyses/word_parts_tokens_prereg.md`.", "",
           f"- Voynich-parts table generator, 20 runs: mean {np.mean(gen):.3f}, highest **{hi:.3f}**",
           f"- Plain languages ({len(langs)} texts): lowest **{lo:.3f}** ({min(langs, key=langs.get)}), "
           f"highest {max(langs.values()):.3f}", ""]
    out += [f"- Voynich {k}: **{v:.3f}** → {'in between' if ok[k] else 'NOT in between'}" for k, v in V.items()]
    out += ["", f"**Decision: {'IN BETWEEN CONFIRMED' if all(ok.values()) else 'NOT CONFIRMED'}**", "",
            "## Plain languages", "", "| Text | Dependence |", "|---|---|"]
    out += [f"| {k} | {v:.3f} |" for k, v in sorted(langs.items(), key=lambda x: x[1])]
    out += ["", "## Systems (descriptive)", "", "| System | Dependence |", "|---|---|"]
    out += [f"| {k} | {v:.3f} |" for k, v in sorted(desc.items(), key=lambda x: x[1])]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "word_parts_tokens_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
