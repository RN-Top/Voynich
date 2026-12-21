#!/usr/bin/env python3
"""Is the bath section closer to the Trotula? (analyses/trotula_bath_prereg.md)

    python analyses/trotula_bath_test.py
"""
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import fingerprint_test as F  # noqa: E402
from plant_star_test import words_of  # noqa: E402

WIN = 3000


def vec(ws):
    w = [ws[i:i + WIN] for i in range(0, len(ws) - WIN + 1, WIN)]
    return np.mean([F.feats(x) for x in w], axis=0)


def latin_words(path):
    t = path.read_text(encoding="utf-8", errors="ignore").lower()
    t = re.sub(r"<[^>]*>|\[[^\]]*\]", " ", t).replace("v", "u").replace("j", "i")
    return [tuple(w) for w in re.findall(r"[a-z]+", t)]


def voynich():
    meta, bath, hb = {}, [], []
    for line in open(ROOT / "Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            meta[h.group(1)] = (d.get("I"), d.get("L"))
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if not m or not m.group(3).startswith("P"):
            continue
        ws = [tuple(F.MULTI.findall(w)) for w in words_of(m.group(4))]
        if meta[m.group(1)][0] == "B":
            bath += ws
        elif meta[m.group(1)] == ("H", "B"):
            hb += ws
    return bath, hb


def main():
    bath, hb = voynich()
    files = sorted((ROOT / "Data/reference/medieval_latin").glob("latin_*.txt"))
    lat = {f.stem.replace("latin_", ""): vec(latin_words(f)) for f in files}
    names = list(lat)
    X = np.array([lat[n] for n in names])
    mu, sd = X.mean(0), np.where(X.std(0) > 0, X.std(0), 1)
    z = lambda v: (v - mu) / sd
    Z = (X - mu) / sd
    vb, vh = z(vec(bath)), z(vec(hb))
    lean = np.linalg.norm(Z - vh, axis=1) - np.linalg.norm(Z - vb, axis=1)
    order = np.argsort(-lean)
    rank = {names[i]: r + 1 for r, i in enumerate(order)}
    n = len(names)
    p = {1: rank["trotula"] / n, 2: rank["viterbo_de_balneis"] / n}
    ps = sorted([(p[1], 1), (p[2], 2)])
    holm, run = {}, 0
    for r, (q, k) in enumerate(ps):
        run = max(run, min(1, q * (2 - r)))
        holm[k] = run
    out = ["# Is the bath section closer to the Trotula?", "", "Pre-registration: `analyses/trotula_bath_prereg.md`.", "",
           f"Voynich bath {len(bath)} words, herbal B {len(hb)} words; {n} medieval Latin texts.", "",
           "| Test | Rank (1 = most bath-leaning) | p | Holm p | Pass |", "|---|---|---|---|---|",
           f"| 1. Trotula | {rank['trotula']} of {n} | {p[1]:.2f} | {holm[1]:.2f} | {'yes' if holm[1] < 0.05 else 'no'} |",
           f"| 2. Viterbo baths | {rank['viterbo_de_balneis']} of {n} | {p[2]:.2f} | {holm[2]:.2f} | {'yes' if holm[2] < 0.05 else 'no'} |",
           "", f"**Decision: test 1 {'SUPPORTED' if holm[1] < 0.05 else 'not supported'}; test 2 {'SUPPORTED' if holm[2] < 0.05 else 'not supported'}**",
           "", "## Full ranking (description only)", "", "| Rank | Text | Bath-lean |", "|---|---|---|"]
    for r, i in enumerate(order):
        out.append(f"| {r + 1} | {names[i]} | {lean[i]:+.2f} |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "trotula_bath_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
