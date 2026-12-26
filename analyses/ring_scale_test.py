"""Ring scale test: see analyses/ring_scale_prereg.md."""
import re
import sys
import numpy as np
sys.path.insert(0, "analyses")
from plant_star_test import words_of

CORPUS = "Data/Zl3b-n.txt"
RING = "oldrvxkmftyc"
SEED, N = 20261226, 10000


def load():
    lang, out = {}, {"A": [], "B": []}
    for line in open(CORPUS, encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f\w+)>\s+<!.*\$L=(\w)", line)
        if h:
            lang[h.group(1)] = h.group(2)
            continue
        m = re.match(r"<(f[^.]+)\.[^,]+,.[PL]\w*>\s+(.*)", line)
        if not m or m.group(1) == "f57v":
            continue
        L = lang.get(m.group(1))
        if L in out:
            out[L] += words_of(m.group(2))
    return out


def pairs(words):
    a, b = [], []
    for w in words:
        r = [RING.index(c) for c in w if c in RING]
        a += r[:-1]
        b += r[1:]
    return np.array(a), np.array(b)


def mean_step(a, b, perm):
    return np.abs(perm[a] - perm[b]).mean()


def main():
    rng = np.random.default_rng(SEED)
    data = load()
    rows, ps = [], {}
    for L in "AB":
        a, b = pairs(data[L])
        ident = np.arange(12)
        obs = mean_step(a, b, ident)
        rev = mean_step(a, b, 11 - ident)
        null = np.array([mean_step(a, b, rng.permutation(12)) for _ in range(N)])
        p = (1 + (null <= obs).sum()) / (N + 1)
        ps[L] = p
        rows.append((L, len(data[L]), len(a), obs, rev, null.mean(),
                     np.percentile(null, 2.5), p))
    order = sorted(ps, key=ps.get)
    holm, run = {}, 0
    for i, L in enumerate(order):
        run = max(run, min(1, ps[L] * (2 - i)))
        holm[L] = run
    out = ["# Ring scale test", "",
           "| Lang | words | steps | ring mean step | reversed | shuffle mean "
           "| shuffle 2.5% | p | Holm |", "|---|---|---|---|---|---|---|---|---|"]
    for L, nw, ns, o, r, nm, lo, p in rows:
        out.append(f"| {L} | {nw} | {ns} | {o:.3f} | {r:.3f} | {nm:.3f} "
                   f"| {lo:.3f} | {p:.4f} | {holm[L]:.4f} |")
    txt = "\n".join(out) + "\n"
    open("output/ring_scale_report.md", "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
