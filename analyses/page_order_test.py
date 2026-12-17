#!/usr/bin/env python3
"""Does the text flow from page to page? (analyses/page_order_prereg.md)

    python analyses/page_order_test.py
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of, CORPUS_PATH  # noqa: E402
from parser import ensure_full_corpus  # noqa: E402

SEED, N, MINW = 20261218, 10_000, 30


def main():
    ensure_full_corpus()
    meta, text, order = {}, defaultdict(list), []
    for line in open(CORPUS_PATH, encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            meta[h.group(1)] = (d.get("I", "?"), d.get("L", "?"), d.get("H", "?"))
            order.append(h.group(1))
            continue
        m = re.match(r"<(f[^.>]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if m:
            text[m.group(1)] += words_of(m.group(4))
    pages = [p for p in order if len(text[p]) >= MINW and re.match(r"f\d+[rv]", p)]
    leaf = {p: int(re.match(r"f(\d+)", p).group(1)) for p in pages}
    side = {p: re.match(r"f\d+([rv])", p).group(1) for p in pages}
    vocab = {w: i for i, w in enumerate(sorted({w for p in pages for w in text[p]}))}
    X = np.zeros((len(pages), len(vocab)))
    for i, p in enumerate(pages):
        for w, c in Counter(text[p]).items():
            X[i, vocab[w]] = c
    X /= np.linalg.norm(X, axis=1, keepdims=True)
    S = X @ X.T
    idx = {p: i for i, p in enumerate(pages)}
    same, nxt = [], []
    for a, b in zip(pages, pages[1:]):
        if meta[a] != meta[b]:
            continue
        if leaf[a] == leaf[b] and side[a] == "r" and side[b] == "v":
            same.append((a, b))
        elif leaf[b] == leaf[a] + 1 and side[a] == "v" and side[b] == "r":
            nxt.append((a, b))
    groups = defaultdict(list)
    for p in pages:
        groups[meta[p]].append(idx[p])
    rng = np.random.default_rng(SEED)

    def stat(pairs, perm):
        return np.mean([S[perm[idx[a]], perm[idx[b]]] for a, b in pairs])
    ident = np.arange(len(pages))
    obs = [stat(same, ident), stat(nxt, ident)]
    nulls = [[], []]
    for _ in range(N):
        perm = ident.copy()
        for g in groups.values():
            g = np.array(g)
            perm[g] = rng.permutation(g)
        nulls[0].append(stat(same, perm))
        nulls[1].append(stat(nxt, perm))
    nulls = [np.array(x) for x in nulls]
    ps = [(np.sum(nulls[k] >= obs[k]) + 1) / (N + 1) for k in range(2)]
    o = sorted(range(2), key=lambda k: ps[k])
    holm, run = [0, 0], 0
    for k, i in enumerate(o):
        run = max(run, min(1, (2 - k) * ps[i]))
        holm[i] = run
    v = lambda q: "SUPPORTED" if q < 0.01 else "NOT SUPPORTED"
    out = ["# Does the text flow from page to page?", "",
           f"Pre-registration: `analyses/page_order_prereg.md`. {len(pages)} pages; {len(same)} same-leaf and "
           f"{len(nxt)} next-leaf neighbour pairs within one section/dialect/scribe.", "",
           "| Neighbours | Mean similarity | Shuffled (mean) | p | p (Holm) | Result |", "|---|---|---|---|---|---|",
           f"| 1 Same leaf (front → back) | {obs[0]:.3f} | {nulls[0].mean():.3f} | {ps[0]:.3g} | {holm[0]:.3g} | {v(holm[0])} |",
           f"| 2 Next leaf (back → next front) | {obs[1]:.3f} | {nulls[1].mean():.3f} | {ps[1]:.3g} | {holm[1]:.3g} | {v(holm[1])} |",
           "", "## Next-leaf junctions, least alike first (descriptive; group mean shown for scale)", "",
           "| From | To | Similarity | Group mean |", "|---|---|---|---|"]
    gm = {}
    for key, g in groups.items():
        sub = S[np.ix_(g, g)]
        gm[key] = (sub.sum() - len(g)) / max(1, len(g) * (len(g) - 1))
    for a, b in sorted(nxt, key=lambda x: S[idx[x[0]], idx[x[1]]]):
        out.append(f"| {a} | {b} | {S[idx[a], idx[b]]:.3f} | {gm[meta[a]]:.3f} |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "page_order_report.md").write_text(rep, encoding="utf-8")
    print("\n".join(out[:12]))


if __name__ == "__main__":
    main()
