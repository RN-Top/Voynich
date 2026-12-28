"""Sun/moon metals test: see analyses/sun_moon_metals_prereg.md."""
import re
import sys
from collections import Counter
import numpy as np
sys.path.insert(0, "analyses")
from plant_star_test import words_of

CORPUS = "Data/Zl3b-n.txt"
SEED, N = 20261228, 10000
SUN = {f"f67v1.{i}" for i in range(13, 30)}
MOON = {"f68r1.37", "f68r2.6", "f68r3.22"}
BINS = [0, 1, 2, 4, 8, 16]


def fbin(n):
    return max(i for i, b in enumerate(BINS) if n >= b)


def load():
    sec, lines = {}, []
    for line in open(CORPUS, encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f\w+)>\s+<!(.*)>", line)
        if h:
            sec[h.group(1)] = dict(re.findall(r"\$(\w)=(\w+)", h.group(2))).get("I")
            continue
        m = re.match(r"<((f[^.]+)\.(\w+)),.(\w)\w*>\s+(.*)", line)
        if m:
            loc, pg, _, kind, txt = m.groups()
            lines.append((loc, pg, kind, words_of(txt)))
    return sec, lines


def main():
    rng = np.random.default_rng(SEED)
    sec, lines = load()
    sun, moon, ctrl = set(), set(), set()
    recipe, outside = Counter(), Counter()
    for loc, pg, kind, ws in lines:
        s = sec.get(pg)
        if loc in SUN:
            sun |= set(ws)
            continue
        if loc in MOON:
            moon |= set(ws)
            continue
        if s == "S":
            recipe.update(ws)
        elif s not in ("A", "C", "Z"):
            outside.update(ws)
        if s in ("A", "C", "Z") and kind in "LRC":
            ctrl |= set(ws)
    src = sorted(sun | moon)
    ctrl = sorted(ctrl - set(src))
    key = lambda w: (fbin(outside[w]), len(w))
    pool = {}
    for w in ctrl:
        pool.setdefault(fbin(outside[w]), []).append(w)
    hit = lambda w: recipe[w] > 0
    obs = np.mean([hit(w) for w in src])
    cand, widened = [], []
    for w in src:
        b = pool.get(fbin(outside[w]), [])
        for tol in (1, 2, 3, 99):
            c = [x for x in b if abs(len(x) - len(w)) <= tol]
            if c:
                break
        widened.append((w, tol)) if tol > 1 else None
        cand.append(np.array([hit(x) for x in c], float))
    null = np.array([np.mean([c[rng.integers(len(c))] for c in cand]) for _ in range(N)])
    p = (1 + (null >= obs).sum()) / (N + 1)
    part = lambda S: (np.mean([hit(w) for w in S]), len(S))
    out = ["# Sun/moon metals test", "",
           f"- Sun/moon word types: {len(src)} (sun {len(sun)}, moon {len(moon)}); control pool {len(ctrl)}",
           f"- Share appearing on recipe pages: **{obs:.3f}**",
           f"- Matched controls: mean {null.mean():.3f}, 95th pct {np.percentile(null, 95):.3f}",
           f"- p = {p:.4f}",
           f"- Length rule widened for: {widened or 'none'}", "",
           f"- Sun only: {part(sun)[0]:.3f} of {part(sun)[1]}; moon only: {part(moon)[0]:.3f} of {part(moon)[1]}",
           "", "Sun/moon words found on recipe pages (recipe count / count elsewhere):", ""]
    for w in sorted([w for w in src if hit(w)], key=lambda w: -recipe[w]):
        tag = ("sun" if w in sun else "") + ("+moon" if w in moon else "")
        out.append(f"- {w} ({tag.strip('+')}): {recipe[w]} / {outside[w]}")
    txt = "\n".join(out) + "\n"
    open("output/sun_moon_metals_report.md", "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
