"""Recipe-only metals test: see analyses/recipe_only_metals_prereg.md."""
import re
import sys
from collections import Counter, defaultdict
import numpy as np
sys.path.insert(0, "analyses")
from plant_star_test import words_of

LAT = "Data/reference/medieval_latin/latin_"
STEMS = tuple(("argent ferr plumb stagn stann cupr litarg ceruss cerus uitriol alum sulphur sulfur "
         "mercur arsenic antimon auripigment calcant aur").split())
EAR = {"auri", "auris", "aure", "aurem", "auribus", "aurium"}
BINS = [1, 2, 4, 8, 16]
SEED, N = 20261229, 10000


def latin(name):
    t = open(LAT + name, encoding="utf-8").read().lower().replace("j", "i").replace("v", "u")
    return Counter(re.findall(r"[a-z]+", t))


def fbin(n):
    return max(i for i, b in enumerate(BINS) if n >= b)


def part1():
    rng = np.random.default_rng(SEED)
    rec = latin("platearius_practica.txt") + latin("trotula.txt")
    herb = latin("macer_floridus.txt")
    metal = sorted(w for w in rec if w.startswith(STEMS) and w not in EAR)
    only = lambda w: herb[w] == 0
    obs = np.mean([only(w) for w in metal])
    others = [w for w in rec if w not in set(metal)]
    pool = defaultdict(list)
    for w in others:
        pool[fbin(rec[w])].append(w)
    cand = []
    for w in metal:
        b = pool[fbin(rec[w])]
        c = [x for x in b if abs(len(x) - len(w)) <= 1] or b
        cand.append(np.array([only(x) for x in c], float))
    null = np.array([np.mean([c[rng.integers(len(c))] for c in cand]) for _ in range(N)])
    p = (1 + (null >= obs).sum()) / (N + 1)
    return metal, rec, herb, obs, null, p


def part2():
    sec, pages = {}, defaultdict(Counter)
    for line in open("Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f\w+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            sec[h.group(1)] = (d.get("I"), d.get("L"))
            continue
        m = re.match(r"<(f[^.]+)\.[^,]+,.[PL]\w*>\s+(.*)", line)
        if m:
            pages[m.group(1)].update(words_of(m.group(2)))
    rec, herb, npg = Counter(), Counter(), Counter()
    for p, c in pages.items():
        if sec.get(p) == ("S", "B"):
            rec.update(c)
            npg.update(c.keys())
        elif sec.get(p) == ("H", "B"):
            herb.update(c)
    hits = [w for w in rec if rec[w] >= 5 and npg[w] >= 3 and herb[w] == 0]
    return sorted(hits, key=lambda w: -rec[w]), rec, npg


def main():
    metal, rec, herb, obs, null, p = part1()
    out = ["# Recipe-only metals test", "", "## Part 1: Latin control", "",
           f"- Metal/mineral types in Practica+Trotula: {len(metal)}",
           f"- Share absent from Macer: **{obs:.3f}**",
           f"- Matched words: mean {null.mean():.3f}, 95th pct {np.percentile(null, 95):.3f}",
           f"- p = {p:.4f} -> method {'WORKS' if p < 0.05 else 'does NOT work'}", "",
           "Types (recipe count / Macer count):", "",
           ", ".join(f"{w} {rec[w]}/{herb[w]}" for w in metal), "",
           "## Part 2: Voynich recipe-only words (B: recipes vs herbal B)", ""]
    hits, vrec, npg = part2()
    out.append(f"{len(hits)} words with >=5 uses on >=3 recipe pages and none on herbal B:")
    out.append("")
    out += [f"- {w}: {vrec[w]} uses on {npg[w]} pages" for w in hits]
    txt = "\n".join(out) + "\n"
    open("output/recipe_only_metals_report.md", "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
