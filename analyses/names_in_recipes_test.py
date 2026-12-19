#!/usr/bin/env python3
"""Do the plant names turn up in the recipes? (analyses/names_in_recipes_prereg.md)

    python analyses/names_in_recipes_test.py
"""
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402

SEED, N = 20261218, 10000
G = re.compile(r"^(cth|ckh|cph|cfh|[ptkf])")


def read():
    sec, plant, comp, recipe, seen = {}, [], [], Counter(), set()
    prev_end = True
    for line in open(ROOT / "Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            sec[h.group(1)] = dict(re.findall(r"\$(\w)=(\w+)", h.group(2))).get("I")
            prev_end = True
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),(.)(\w+)>\s+(.*)", line)
        if not m or not m.group(4).startswith("P"):
            continue
        f, text = m.group(1), m.group(5)
        start = m.group(3) == "@" or prev_end
        prev_end = "<$>" in text
        ws = words_of(text)
        if sec.get(f) == "S":
            recipe.update(ws)
            continue
        if not start or not ws:
            continue
        if sec.get(f) == "H" and f not in seen:
            plant.append(ws[0])
            seen.add(f)
        else:
            comp.append(ws[0])
    return plant, comp, recipe


def main():
    rng = np.random.default_rng(SEED)
    plant, comp, recipe = read()
    tests = {"exact": lambda w: w in recipe, "nogallows": lambda w: G.sub("", w) in recipe}
    res = {}
    for k, hit in tests.items():
        obs = np.mean([hit(w) for w in plant])
        ch = np.array([hit(w) for w in comp])
        null = np.array([ch[rng.choice(len(comp), len(plant), replace=False)].mean() for _ in range(N)])
        res[k] = (obs, null.mean(), (1 + (null >= obs).sum()) / (N + 1))
    ps = sorted(res, key=lambda k: res[k][2])
    holm, run = {}, 0
    for r, k in enumerate(ps):
        run = max(run, min(1, res[k][2] * (2 - r)))
        holm[k] = run
    ok = min(holm.values()) < 0.05
    out = ["# Do the plant names turn up in the recipes?", "",
           "Pre-registration: `analyses/names_in_recipes_prereg.md`.", "",
           f"Plant words {len(plant)}; comparison openers {len(comp)}; recipe words {sum(recipe.values())}.", "",
           "| Test | Plant words found in recipes | Comparison | p | Holm p | Pass |", "|---|---|---|---|---|---|"]
    for k, nm in (("exact", "1. Exact word"), ("nogallows", "2. Opening gallows dropped")):
        o, m, p = res[k]
        out.append(f"| {nm} | {o:.3f} | {m:.3f} | {p:.4f} | {holm[k]:.4f} | {'yes' if holm[k] < 0.05 else 'no'} |")
    out += ["", f"**Decision: {'SUPPORTED' if ok else 'NOT SUPPORTED'}**", "",
            "Plant words found in recipes, gallows dropped (word → recipe form, count): " +
            ", ".join(f"`{w}`→`{G.sub('', w)}` ({recipe[G.sub('', w)]})" for w in plant if G.sub("", w) in recipe)]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "names_in_recipes_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
