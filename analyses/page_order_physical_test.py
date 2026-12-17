#!/usr/bin/env python3
"""Do weak page seams fall where the binding is broken? (analyses/page_order_physical_prereg.md)

    python analyses/page_order_physical_test.py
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
CENTRE = {"H": "I"}  # 16-page quires
CENTRE_M = {"J": "K"}  # quire M, 20 pages


def main():
    ensure_full_corpus()
    meta, phys, text, order = {}, {}, defaultdict(list), []
    for line in open(CORPUS_PATH, encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            meta[h.group(1)] = (d.get("I", "?"), d.get("L", "?"), d.get("H", "?"))
            phys[h.group(1)] = (d.get("Q", "?"), d.get("P", "?"))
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
    groups = defaultdict(list)
    for p in pages:
        groups[meta[p]].append(idx[p])
    gm = {k: (S[np.ix_(g, g)].sum() - len(g)) / max(1, len(g) * (len(g) - 1)) for k, g in groups.items()}
    seams = []
    for a, b in zip(pages, pages[1:]):
        if meta[a] != meta[b] or not (leaf[b] == leaf[a] + 1 and side[a] == "v" and side[b] == "r"):
            continue
        (qa, pa), (qb, pb) = phys[a], phys[b]
        if qa != qb:
            cls = "boundary"
        elif (qa in "ABCDEFG" and CENTRE.get(pa) == pb) or (qa == "M" and CENTRE_M.get(pa) == pb):
            cls = "centre"
        else:
            cls = "inside"
        seams.append((a, b, cls, S[idx[a], idx[b]] - gm[meta[a]], qa + "/" + qb))
    ex = np.array([s[3] for s in seams])
    lab = np.array([s[2] for s in seams])

    def t1(l):
        return ex[l != "boundary"].mean() - ex[l == "boundary"].mean()

    def t2(l):
        return ex[l == "centre"].mean() - ex[l == "inside"].mean()
    o1, o2 = t1(lab), t2(lab)
    rng = np.random.default_rng(SEED)
    n1, n2 = [], []
    for _ in range(N):
        l = rng.permutation(lab)
        n1.append(t1(l))
        n2.append(t2(l))
    p1 = (np.sum(np.array(n1) >= o1) + 1) / (N + 1)
    p2 = (np.sum(np.array(n2) >= o2) + 1) / (N + 1)
    h = sorted([(p1, 0), (p2, 1)])
    holm = [0, 0]
    run = 0
    for k, (p, i) in enumerate(h):
        run = max(run, min(1, (2 - k) * p))
        holm[i] = run
    v = lambda q: "SUPPORTED" if q < 0.01 else "NOT SUPPORTED"
    cnt = Counter(lab)
    mean = {c: ex[lab == c].mean() for c in cnt}
    out = ["# Do weak page seams fall where the binding is broken?", "",
           f"Pre-registration: `analyses/page_order_physical_prereg.md`. Seams: {cnt['boundary']} quire boundaries, "
           f"{cnt['centre']} centre folds, {cnt['inside']} other inside quires.", "",
           f"- Mean excess: boundary {mean['boundary']:+.3f}, centre {mean['centre']:+.3f}, inside {mean['inside']:+.3f}", "",
           "| Test | Observed difference | p | p (Holm) | Result |", "|---|---|---|---|---|",
           f"| 1 Boundaries weaker than inside quires | {o1:+.3f} | {p1:.3g} | {holm[0]:.3g} | {v(holm[0])} |",
           f"| 2 Centre folds stronger than other inside seams | {o2:+.3f} | {p2:.3g} | {holm[1]:.3g} | {v(holm[1])} |",
           "", "## Every seam (excess over its group mean)", "", "| From | To | Kind | Quires | Excess |",
           "|---|---|---|---|---|"]
    out += [f"| {a} | {b} | {c} | {q} | {e:+.3f} |" for a, b, c, e, q in sorted(seams, key=lambda s: s[3])]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "page_order_physical_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
