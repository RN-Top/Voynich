"""Metal signs test: see analyses/metal_signs_prereg.md."""
import re
import sys
from collections import Counter, defaultdict
import numpy as np
sys.path.insert(0, "analyses")
from plant_star_test import words_of

CORPUS = "Data/Zl3b-n.txt"
SEED, N = 20261227, 10000
CODE = re.compile(r"@(\d+);")


def load():
    meta, pages = {}, defaultdict(lambda: [0, 0, Counter()])
    for line in open(CORPUS, encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f\w+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            meta[h.group(1)] = (d.get("I"), d.get("L"))
            continue
        m = re.match(r"<(f[^.]+)\.[^,]+,.[PL]\w*>\s+(.*)", line)
        if not m:
            continue
        pg = pages[m.group(1)]
        codes = CODE.findall(m.group(2))
        pg[0] += len(codes)
        pg[2].update(codes)
        pg[1] += len(words_of(m.group(2)))
    return meta, pages


def test(group, other, pages, rng):
    ids = group + other
    c = np.array([pages[p][0] for p in ids], float)
    w = np.array([pages[p][1] for p in ids], float)
    g = np.array([1] * len(group) + [0] * len(other), bool)

    def diff(m):
        return 1000 * (c[m].sum() / w[m].sum() - c[~m].sum() / w[~m].sum())

    obs = diff(g)
    null = np.array([diff(rng.permutation(g)) for _ in range(N)])
    p = (1 + (null >= obs).sum()) / (N + 1)
    ra = 1000 * c[g].sum() / w[g].sum()
    rb = 1000 * c[~g].sum() / w[~g].sum()
    return ra, rb, int(c[g].sum()), int(c[~g].sum()), p


def main():
    rng = np.random.default_rng(SEED)
    meta, pages = load()
    sel = lambda i, l: [p for p, (I, L) in meta.items()
                        if I == i and (l is None or L == l) and pages[p][1] > 0]
    tests = {"A: pharmacy vs herbal A": (sel("P", None), sel("H", "A")),
             "B: recipes vs herbal B": (sel("S", "B"), sel("H", "B"))}
    res = {k: test(g, o, pages, rng) for k, (g, o) in tests.items()}
    order = sorted(res, key=lambda k: res[k][4])
    holm, run = {}, 0
    for i, k in enumerate(order):
        run = max(run, min(1, res[k][4] * (2 - i)))
        holm[k] = run
    out = ["# Metal signs test", "",
           "| Test | pages | rate group /1000 | rate herbal /1000 | signs group "
           "| signs herbal | p | Holm |", "|---|---|---|---|---|---|---|---|"]
    for k, (g, o) in tests.items():
        ra, rb, ca, cb, p = res[k]
        out.append(f"| {k} | {len(g)} vs {len(o)} | {ra:.2f} | {rb:.2f} | {ca} | {cb} "
                   f"| {p:.4f} | {holm[k]:.4f} |")
    out += ["", "## Codes on recipe and pharmacy pages", ""]
    for name, ids in (("pharmacy", tests["A: pharmacy vs herbal A"][0]),
                      ("recipes", tests["B: recipes vs herbal B"][0])):
        tot, where = Counter(), defaultdict(set)
        for p in ids:
            for c, n in pages[p][2].items():
                tot[c] += n
                where[c].add(p)
        rep = [c for c in tot if len(where[c]) > 1]
        out.append(f"- {name}: " + (", ".join(f"@{c} x{n} ({len(where[c])} pages)"
                                             for c, n in tot.most_common()) or "none"))
        out.append(f"  - codes on more than one page: {', '.join('@'+c for c in rep) or 'none'}")
    txt = "\n".join(out) + "\n"
    open("output/metal_signs_report.md", "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
