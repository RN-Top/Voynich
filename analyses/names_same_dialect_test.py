#!/usr/bin/env python3
"""Plant names where ingredients are discussed, within one Currier language.
(analyses/names_same_dialect_prereg.md)

    python analyses/names_same_dialect_test.py
"""
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402

SEED, N = 20261218, 10000
TARGET = {"A": "P", "B": "S"}


def read():
    meta, plant, comp, target, seen = {}, {"A": [], "B": []}, {"A": [], "B": []}, {"A": set(), "B": set()}, set()
    prev_end = True
    for line in open(ROOT / "Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            meta[h.group(1)] = (d.get("I"), d.get("L"))
            prev_end = True
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),(.)(\w+)>\s+(.*)", line)
        if not m:
            continue
        f, loc, text = m.group(1), m.group(4), m.group(5)
        sec, lang = meta.get(f, (None, None))
        ws = words_of(text)
        for L, s in TARGET.items():
            if sec == s:
                target[L].update(ws)
        if not loc.startswith("P"):
            continue
        start = m.group(3) == "@" or prev_end
        prev_end = "<$>" in text
        if not start or not ws or lang not in plant:
            continue
        if sec == "H" and f not in seen:
            plant[lang].append(ws[0])
            seen.add(f)
        elif sec != TARGET[lang]:
            comp[lang].append(ws[0])
    return plant, comp, target


def main():
    rng = np.random.default_rng(SEED)
    plant, comp, target = read()
    res = {}
    for L in ("A", "B"):
        obs = np.mean([w in target[L] for w in plant[L]])
        ch = np.array([w in target[L] for w in comp[L]])
        k = len(plant[L])
        null = np.array([ch[rng.choice(len(ch), k, replace=False)].mean() for _ in range(N)])
        res[L] = (obs, null.mean(), (1 + (null >= obs).sum()) / (N + 1), k, len(ch))
    ps = sorted(res, key=lambda k: res[k][2])
    holm, run = {}, 0
    for r, k in enumerate(ps):
        run = max(run, min(1, res[k][2] * (2 - r)))
        holm[k] = run
    ok = min(holm.values()) < 0.05
    out = ["# Plant names where ingredients are discussed, within one writing style", "",
           "Pre-registration: `analyses/names_same_dialect_prereg.md`.", "",
           "| Test | Plant words | Comparison openers | Plant words found | Comparison found | p | Holm p | Pass |",
           "|---|---|---|---|---|---|---|---|"]
    for L, nm in (("A", "A: herbal A → pharmacy (A)"), ("B", "B: herbal B → recipes (B)")):
        o, m, p, k, n = res[L]
        out.append(f"| {nm} | {k} | {n} | {o:.3f} | {m:.3f} | {p:.4f} | {holm[L]:.4f} | {'yes' if holm[L] < 0.05 else 'no'} |")
    out += ["", f"**Decision: {'SUPPORTED' if ok else 'NOT SUPPORTED'}**", ""]
    for L in ("A", "B"):
        out.append(f"Found ({L}): " + ", ".join(f"`{w}`" for w in plant[L] if w in target[L]))
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "names_same_dialect_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
