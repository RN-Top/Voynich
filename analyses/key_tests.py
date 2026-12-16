#!/usr/bin/env python3
"""Three key tests for the f57v / f66r sheet (analyses/key_tests_prereg.md)

    python analyses/key_tests.py
"""
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of, show  # noqa: E402

CORPUS = ROOT / "Data" / "Zl3b-n.txt"
SEED = 20261216
P = lambda n: chr(0xE000 + n)
RING = ["o", "l", "d", "r", "v", "x", "k", "m", "f", P(169), "v", "t", "r",
        P(170), P(171), "y", "c", P(172)]
ABC = "abcdefghiklmnopqrs"


def read():
    rows = []
    for line in open(CORPUS, encoding="utf-8", errors="ignore"):
        m = re.match(r"<(f[^.>]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if m:
            rows.append((m.group(1), int(m.group(2)), m.group(3), words_of(m.group(4))))
    return rows


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    out, run = [0.0] * len(ps), 0.0
    for k, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - k) * ps[i]))
        out[i] = run
    return out


def test1(rows, rng):
    col = [w[0] if w else "" for f, n, c, w in rows if f == "f66r" and 16 <= n <= 49]
    lines = [w[0] if w else "" for f, n, c, w in rows if f == "f66r" and 50 <= n <= 81]

    def best(c):
        res = []
        for s in range(-3, 4):
            res.append(sum(1 for i, sg in enumerate(c)
                           if sg and 0 <= i + s < len(lines) and sg in lines[i + s]))
        return max(res), res
    obs, per = best(col)
    null = np.array([best(list(rng.permutation(col)))[0] for _ in range(10_000)])
    p = (np.sum(null >= obs) + 1) / 10_001
    return obs, null.mean(), p, per


def latin_vocab():
    v = set()
    for f in (ROOT / "Data" / "reference").glob("latin_*.txt"):
        t = f.read_text(encoding="utf-8", errors="ignore").lower()
        t = t.replace("j", "i").replace("v", "u").replace("w", "u")
        v.update(re.findall(r"[a-z]+", t))
    return v


def test2(rows, rng):
    vocab = latin_vocab()
    ringset = set(RING)
    toks = Counter(w for f, n, c, ws in rows if f != "f57v" for w in ws
                   if len(w) >= 2 and set(w) <= ringset)
    total = sum(toks.values())

    def score(ring):
        best, bi = -1, None
        for d in (1, -1):
            for s in range(18):
                seq = [ring[(s + d * i) % 18] for i in range(18)]
                key = {}
                for i, g in enumerate(seq):
                    key.setdefault(g, ABC[i])
                hit = sum(c for w, c in toks.items() if "".join(key[g] for g in w) in vocab)
                if hit > best:
                    best, bi = hit, (s, d, key)
        return best / total, bi
    obs, (s, d, key) = score(RING)
    null = np.array([score([RING[i] for i in rng.permutation(18)])[0] for _ in range(2_000)])
    p = (np.sum(null >= obs) + 1) / 2_001
    sample = [(show(w), "".join(key[g] for g in w), c) for w, c in toks.most_common(12)]
    return obs, null.mean(), p, total, len(toks), (s, d), sample


def test3(rows, rng):
    alone, occ = Counter(), Counter()
    for f, n, c, ws in rows:
        if f == "f57v":
            continue
        for w in ws:
            if c.startswith("P"):
                for g in w:
                    occ[g] += 1
                if len(w) == 1:
                    alone[w] += 1
            else:
                for g in w:
                    occ[g] += 0
    signs = sorted(occ)
    share = lambda s: (sum(alone[g] for g in s) / max(1, sum(occ[g] for g in s)))
    ring = sorted(set(RING))
    obs = share(ring)
    null = np.array([share(list(rng.choice(signs, len(ring), replace=False))) for _ in range(10_000)])
    p = (np.sum(null >= obs) + 1) / 10_001
    per = [(show(g), alone[g], occ[g]) for g in ring]
    return obs, null.mean(), p, per


def main():
    rows = read()
    t1 = test1(rows, np.random.default_rng(SEED))
    t2 = test2(rows, np.random.default_rng(SEED))
    t3 = test3(rows, np.random.default_rng(SEED))
    ph = holm([t1[2], t2[2], t3[2]])
    v = lambda q: "WORKS" if q < 0.01 else "DOES NOT WORK"
    L = ["# Three key tests for the f57v / f66r sheet", "",
         "Pre-registration: `analyses/key_tests_prereg.md`.", "",
         "| Test | Observed | Chance (mean) | p | p (Holm) | Result |", "|---|---|---|---|---|---|",
         f"| 1 Table: column sign in first word of its line | {t1[0]} pairs | {t1[1]:.1f} | {t1[2]:.3g} | {ph[0]:.3g} | {v(ph[0])} |",
         f"| 2 Alphabet order: decoded words that are Latin | {t2[0]:.1%} | {t2[1]:.1%} | {t2[2]:.3g} | {ph[1]:.3g} | {v(ph[1])} |",
         f"| 3 Nomenclator: ring signs standing alone | {t3[0]:.2%} | {t3[1]:.2%} | {t3[2]:.3g} | {ph[2]:.3g} | {v(ph[2])} |",
         "", f"Test 1 matches per shift -3..+3: {t1[3]}",
         f"Test 2: {t2[3]} tokens / {t2[4]} word types made only of ring signs; best reading start {t2[5][0]}, "
         f"{'forwards' if t2[5][1] == 1 else 'backwards'}. Most common words under it:",
         ""] + [f"- {a} -> {b} ({c}x)" for a, b, c in t2[6]] + [
         "", "Test 3 per sign (alone / all occurrences in paragraph text):", ""] + [
         f"- {a}: {b} / {c}" for a, b, c in t3[3]]
    out = "\n".join(L) + "\n"
    (ROOT / "output" / "key_tests_report.md").write_text(out, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
