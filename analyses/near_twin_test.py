#!/usr/bin/env python3
"""Which sign changes between side-by-side near-twin words?
(analyses/near_twin_prereg.md)

    python analyses/near_twin_test.py
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402
from fingerprint_test import MULTI, lev1  # noqa: E402

SEED, N = 20261218, 2000
CORPUS = ROOT / "Data" / "Zl3b-n.txt"


def pages():
    order, lines = [], defaultdict(list)
    for line in open(CORPUS, encoding="utf-8", errors="ignore"):
        m = re.match(r"<(f[^.>]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if not m or not m.group(3).startswith("P"):
            continue
        f = m.group(1)
        if f not in lines:
            order.append(f)
        ws = [tuple(MULTI.findall(w)) for w in words_of(m.group(4))]
        lines[f].append([w for w in ws if w])
    return order, lines


def label(a, b):
    """(position, what) for two words one sign apart."""
    if len(a) == len(b):
        i = next(k for k in range(len(a)) if a[k] != b[k])
        n, what = len(a), "swap " + "/".join(sorted([a[i], b[i]]))
    else:
        if len(a) > len(b):
            a, b = b, a
        i = next(k for k in range(len(b)) if b[:k] + b[k + 1:] == a)
        n, what = len(b), "add/drop " + b[i]
    pos = "first" if i == 0 else "last" if i == n - 1 else "middle"
    return pos, what


def collect(order, lines):
    adj, base = defaultdict(list), defaultdict(list)
    for f in order:
        for l in lines[f]:
            for a, b in zip(l, l[1:]):
                if lev1(a, b):
                    adj[f].append(label(a, b))
        toks = [w for l in lines[f] for w in l]
        for i in range(len(toks)):
            for j in range(i + 3, len(toks)):
                if lev1(toks[i], toks[j]):
                    base[f].append(label(toks[i], toks[j]))
    return adj, base


def draws(base, need, stat, rng):
    out = []
    for _ in range(N):
        s = []
        for f, k in need.items():
            idx = rng.integers(0, len(base[f]), k)
            s += [base[f][i] for i in idx]
        out.append(stat(s))
    return np.array(out)


def main():
    rng = np.random.default_rng(SEED)
    order, lines = pages()
    adj, base = collect(order, lines)
    use = [f for f in order if adj[f] and base[f]]
    need = {f: len(adj[f]) for f in use}
    A = [x for f in use for x in adj[f]]
    res = {}
    for pos in ("last", "first"):
        st = lambda s, p=pos: np.mean([x[0] == p for x in s])
        obs = st(A)
        null = draws(base, need, st, rng)
        res[pos] = (obs, null.mean(), (1 + (null >= obs).sum()) / (N + 1))
    ps = sorted(res, key=lambda k: res[k][2])
    holm = {}
    run = 0
    for r, k in enumerate(ps):
        run = max(run, min(1, res[k][2] * (2 - r)))
        holm[k] = run
    odd = [f for i, f in enumerate(use) if i % 2 == 0]
    even = [f for i, f in enumerate(use) if i % 2 == 1]
    top5 = [w for w, _ in Counter(x[1] for f in odd for x in adj[f]).most_common(5)]
    st3 = lambda s: np.mean([x[1] in top5 for x in s])
    obs3 = st3([x for f in even for x in adj[f]])
    null3 = draws(base, {f: need[f] for f in even}, st3, rng)
    p3 = (1 + (null3 >= obs3).sum()) / (N + 1)

    t1, t2, t3 = holm["last"] < 0.05, holm["first"] < 0.05, p3 < 0.05
    out = ["# Which sign changes between side-by-side near-twin words?", "",
           "Pre-registration: `analyses/near_twin_prereg.md`.", "",
           f"Near-twin pairs: {len(A)} on {len(use)} pages. "
           f"Baseline pairs available: {sum(len(base[f]) for f in use)}.", "",
           "| Test | Near-twins | Baseline (mean of draws) | p | Holm p | Pass |", "|---|---|---|---|---|---|"]
    for k, nm in (("last", "1. Change at last sign"), ("first", "2. Change at first sign")):
        o, m, p = res[k]
        out.append(f"| {nm} | {o:.3f} | {m:.3f} | {p:.4f} | {holm[k]:.4f} | {'yes' if holm[k] < 0.05 else 'no'} |")
    out.append(f"| 3. Top-5 odd-page changes on even pages | {obs3:.3f} | {null3.mean():.3f} | {p3:.4f} | – | {'yes' if t3 else 'no'} |")
    out += ["", "Top 5 changes chosen from odd pages: " + ", ".join(f"`{w}`" for w in top5), ""]
    verdict = []
    if t1: verdict.append("ENDING-LIKE")
    if t2: verdict.append("BEGINNING-LIKE")
    if t3: verdict.append("FIXED SET OF CHANGES (predicts new pages)")
    out.append(f"**Decision: {', '.join(verdict) if verdict else 'ORDINARY VARIATION'}**")
    out += ["", "## Description only (no decision)", "",
            "| Change | Near-twins | Share | Baseline share (all pairs) |", "|---|---|---|---|"]
    ca = Counter(x[1] for x in A)
    cb = Counter(x[1] for f in use for x in base[f])
    nb = sum(cb.values())
    for w, c in ca.most_common(10):
        out.append(f"| `{w}` | {c} | {c / len(A):.3f} | {cb[w] / nb:.3f} |")
    out += ["", "| Position | Near-twins | Baseline share (all pairs) |", "|---|---|---|"]
    pa = Counter(x[0] for x in A)
    pb = Counter(x[0] for f in use for x in base[f])
    for p in ("first", "middle", "last"):
        out.append(f"| {p} | {pa[p] / len(A):.3f} | {pb[p] / nb:.3f} |")
    ex = Counter()
    for f in use:
        for l in lines[f]:
            for a, b in zip(l, l[1:]):
                if lev1(a, b):
                    ex[("".join(a), "".join(b))] += 1
    out += ["", "Most common near-twin pairs: " +
            ", ".join(f"`{a} {b}` ({c})" for (a, b), c in ex.most_common(10))]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "near_twin_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
