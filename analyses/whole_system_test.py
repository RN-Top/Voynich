#!/usr/bin/env python3
"""Whole-book picture-text system test (analyses/whole_system_prereg.md)

    python analyses/whole_system_test.py path/to/Full_voynich.pdf
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import mannwhitneyu

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of, show, CORPUS_PATH  # noqa: E402
import colour_test as C  # noqa: E402
import image_text_open_test as O  # noqa: E402

SEED, N, N3 = 20261217, 10_000, 1_000
COLS = ["red", "brown/yellow", "green", "blue", "purple"]


def read_pages():
    meta, text, order = {}, defaultdict(list), []
    for line in open(CORPUS_PATH, encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            meta[h.group(1)] = (d.get("I", "?"), d.get("L", "?"), d.get("H", "?"))
            order.append(h.group(1))
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if m:
            text[m.group(1)] += words_of(m.group(4))
    return order, text, meta


def z(X):
    s = X.std(0)
    s[s == 0] = 1
    return (X - X.mean(0)) / s


def dist(X):
    return np.linalg.norm(X[:, None] - X[None], axis=2)


def strat_perm(strata, rng):
    perm = np.arange(len(strata))
    for s in set(strata):
        idx = np.where(np.array(strata) == s)[0]
        perm[idx] = rng.permutation(idx)
    return perm


def main(pdf):
    order, text, meta = read_pages()
    imgs = C.image_numbers()
    pages = [f for f in order if f in imgs and len(text[f]) >= 20]
    I = np.array([O.img_features(O.load(pdf, imgs[f])) for f in pages], float)
    T = np.array([O.txt_features(text[f]) for f in pages], float)
    strata = [meta[f] for f in pages]
    n = len(pages)
    iu = np.triu_indices(n, 1)
    DI = dist(z(I))
    DT = dist(z(T))
    vocab = sorted({w for f in pages for w in text[f]})
    vi = {w: k for k, w in enumerate(vocab)}
    V = np.zeros((n, len(vocab)))
    for a, f in enumerate(pages):
        for w, c in Counter(text[f]).items():
            V[a, vi[w]] = c
    Vn = V / np.linalg.norm(V, axis=1, keepdims=True)
    DV = 1 - Vn @ Vn.T
    rng = np.random.default_rng(SEED)

    def mantel(D2):
        b = D2[iu]
        obs = np.corrcoef(DI[iu], b)[0, 1]
        null = []
        for _ in range(N):
            p = strat_perm(strata, rng)
            null.append(np.corrcoef(DI[np.ix_(p, p)][iu], b)[0, 1])
        null = np.array(null)
        return obs, null.mean(), (np.sum(null >= obs) + 1) / (N + 1)
    t1, t2 = mantel(DT), mantel(DV)
    herb = [k for k, f in enumerate(pages) if meta[f][0] == "H"]
    hstrata = [strata[k] for k in herb]
    Ih = I[herb, :5]
    pres = {}
    for w in vocab:
        has = np.array([w in set(text[pages[k]]) for k in herb])
        if 5 <= has.sum() <= len(herb) - 5:
            pres[w] = has

    def count(Ix, keep=False):
        c, hits = 0, []
        for w, has in pres.items():
            for j in range(5):
                p = mannwhitneyu(Ix[has, j], Ix[~has, j]).pvalue
                if p < 0.01:
                    c += 1
                    if keep:
                        hits.append((p, w, COLS[j], Ix[has, j].mean() - Ix[~has, j].mean()))
        return c, hits
    obs3, hits = count(Ih, True)
    null3 = np.array([count(Ih[strat_perm(hstrata, rng)])[0] for _ in range(N3)])
    p3 = (np.sum(null3 >= obs3) + 1) / (N3 + 1)
    ps = [t1[2], t2[2], p3]
    o = sorted(range(3), key=lambda k: ps[k])
    holm, run = [0] * 3, 0
    for k, i in enumerate(o):
        run = max(run, min(1, (3 - k) * ps[i]))
        holm[i] = run
    v = lambda q: "SUPPORTED" if q < 0.01 else "NOT SUPPORTED"
    out = ["# Whole-book picture-text system test", "",
           f"Pre-registration: `analyses/whole_system_prereg.md`. {n} pages; {len(set(strata))} section/dialect/"
           f"scribe strata; {len(herb)} herbal pages, {len(pres)} words tested for colour.", "",
           "| Test | Observed | Chance (mean) | p | p (Holm) | Result |", "|---|---|---|---|---|---|",
           f"| 1 Look-alike pages read alike (text features) | r = {t1[0]:+.3f} | {t1[1]:+.3f} | {t1[2]:.3g} | {holm[0]:.3g} | {v(holm[0])} |",
           f"| 2 Look-alike pages read alike (vocabulary) | r = {t2[0]:+.3f} | {t2[1]:+.3f} | {t2[2]:.3g} | {holm[1]:.3g} | {v(holm[1])} |",
           f"| 3 Colour words (herbal) | {obs3} word–colour pairs | {null3.mean():.1f} | {p3:.3g} | {holm[2]:.3g} | {v(holm[2])} |",
           "", "## Word–colour pairs with p < 0.01 (descriptive)", "", "| Word | Colour | More/less on pages with the word | p |",
           "|---|---|---|---|"]
    out += [f"| {show(w)} | {c} | {'more' if d > 0 else 'less'} ({d:+.2f}) | {p:.2g} |" for p, w, c, d in sorted(hits)]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "whole_system_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main(sys.argv[1])
