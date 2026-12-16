#!/usr/bin/env python3
"""Open-ended fingerprint comparison (analyses/fingerprint_prereg.md)

    python analyses/fingerprint_test.py
"""
import math
import random
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402

SEED, WIN = 20261216, 4000
CORPUS = ROOT / "Data" / "Zl3b-n.txt"
VOW = set("aeiouy")
MULTI = re.compile(r"cth|ckh|cph|cfh|ch|sh|[-]|.")
FEATS = ["mean len", "sd len", "h1", "h2", "TTR", "hapax", "word H", "exact rep",
         "near rep", "first H", "last H"]


def voynich():
    a, b, order = [], [], []
    for line in open(CORPUS, encoding="utf-8", errors="ignore"):
        m = re.match(r"<(f[^.>]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if not m or not m.group(3).startswith("P"):
            continue
        f = m.group(1)
        if f not in order:
            order.append(f)
        ws = [tuple(MULTI.findall(w)) for w in words_of(m.group(4))]
        (a if order.index(f) % 2 == 0 else b).extend(ws)
    return a, b


def base(name):
    t = (ROOT / "Data" / "reference" / name).read_text(encoding="utf-8", errors="ignore").lower()
    t = t.replace("j", "i").replace("v", "u").replace("w", "u")
    return [tuple(w) for w in re.findall(r"[a-z]+", t)]


def ent(c):
    n = sum(c.values())
    return -sum(v / n * math.log2(v / n) for v in c.values())


def lev1(a, b):
    if a == b or abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    if len(a) > len(b):
        a, b = b, a
    return any(b[:i] + b[i + 1:] == a for i in range(len(b)))


def feats(ws):
    L = np.array([len(w) for w in ws])
    c1, c2, ctx = Counter(), Counter(), Counter()
    for w in ws:
        s = ("^",) + w + ("$",)
        for i in range(1, len(s)):
            c1[s[i]] += 1
            c2[(s[i - 1], s[i])] += 1
            ctx[s[i - 1]] += 1
    n2 = sum(c2.values())
    h2 = -sum(v / n2 * math.log2(v / ctx[k[0]]) for k, v in c2.items())
    wc = Counter(ws)
    pairs = list(zip(ws, ws[1:]))
    return [L.mean(), L.std(), ent(Counter(g for w in ws for g in w)), h2, len(wc) / len(ws),
            sum(1 for v in wc.values() if v == 1) / len(wc), ent(wc),
            sum(a == b for a, b in pairs) / len(pairs), sum(lev1(a, b) for a, b in pairs) / len(pairs),
            ent(Counter(w[0] for w in ws if w)), ent(Counter(w[-1] for w in ws if w))]


def windows(ws):
    return [ws[i:i + WIN] for i in range(0, len(ws) - WIN + 1, WIN)]


# ---- methods ----
def methods(ws, rng):
    letters = sorted({g for w in ws for g in w})
    pool = [chr(0x4E00 + i) for i in range(400)]
    rng.shuffle(pool)
    code2 = {l: (pool[2 * i], pool[2 * i + 1]) for i, l in enumerate(letters)}
    var = {l: (pool[100 + i],) if l in VOW else (pool[100 + i], pool[150 + i]) for i, l in enumerate(letters)}
    homo = {l: [pool[200 + 3 * i + k] for k in range(3)] for i, l in enumerate(letters)}

    def syl(w):
        out, cur = [], ()
        for i, g in enumerate(w):
            cur += (g,)
            if g in VOW and i < len(w) - 1:
                out.append(cur)
                cur = ()
        if cur:
            out.append(cur)
        return out

    def resplit(ws):
        flat = [g for w in ws for g in w]
        out, i = [], 0
        while i < len(flat):
            k = rng.randint(4, 6)
            out.append(tuple(flat[i:i + k]))
            i += k
        return out
    return {
        "plain": ws,
        "vowels dropped": [w[:1] + tuple(g for g in w[1:] if g not in VOW) for w in ws],
        "truncated": [w[:3] + w[-1:] if len(w) > 5 else w for w in ws],
        "verbose 2-sign": [tuple(x for g in w for x in code2[g]) for w in ws],
        "verbose vowel1/cons2": [tuple(x for g in w for x in var[g]) for w in ws],
        "homophonic x3": [tuple(rng.choice(homo[g]) for g in w) for w in ws],
        "syllables as words": [s for w in ws for s in syl(w)],
        "letters sorted": [tuple(sorted(w)) for w in ws],
        "words reversed": [w[::-1] for w in ws],
        "nulls 20%": [tuple(x for g in w for x in ((g, "#") if rng.random() < 0.2 else (g,))) for w in ws],
        "re-spaced 4-6": resplit(ws),
    }


def generators(n, rng):
    abc = list("abcdefghiklmnopqrstu")
    rw = lambda: tuple(rng.choice(abc) for _ in range(rng.randint(2, 8)))
    sc = [rw() for _ in range(50)]
    while len(sc) < n:
        r = rng.random()
        if r < 0.05:
            sc.append(rw())
            continue
        w = list(rng.choice(sc[-100:]))
        if r < 0.65:
            op, i = rng.randint(0, 2), rng.randrange(len(w))
            if op == 0:
                w[i] = rng.choice(abc)
            elif op == 1:
                w.insert(i, rng.choice(abc))
            elif len(w) > 1:
                del w[i]
        sc.append(tuple(w))
    syl = lambda: tuple(rng.choice(abc) for _ in range(rng.randint(1, 3)))
    table = [[syl() for _ in range(12)] for _ in range(3)]
    return {"GEN self-citation": sc, "GEN random letters": [rw() for _ in range(n)],
            "GEN table (prefix+mid+suffix)": [tuple(rng.choice(table[0]) + rng.choice(table[1]) +
                                                    rng.choice(table[2])) for _ in range(n)]}


def main():
    rng = random.Random(SEED)
    va, vb = voynich()
    texts = {}
    for f, nm in [("latin_bede.txt", "Latin Bede"), ("latin_caesar.txt", "Latin Caesar"),
                  ("latin_isidore_plants.txt", "Latin Isidore"), ("italian_dante.txt", "Italian Dante")]:
        for meth, ws in methods(base(f), rng).items():
            texts[f"{nm} | {meth}"] = ws
    texts.update(generators(20000, rng))
    vecs, within = {}, []
    for k, ws in texts.items():
        W = [feats(w) for w in windows(ws)]
        vecs[k] = np.mean(W, axis=0)
        within.append(W)
    VA = np.mean([feats(w) for w in windows(va)], axis=0)
    VB = np.mean([feats(w) for w in windows(vb)], axis=0)
    M = np.array(list(vecs.values()) + [VA, VB])
    sd = M.std(axis=0)
    sd[sd == 0] = 1
    d = lambda x, y: float(np.linalg.norm((np.array(x) - np.array(y)) / sd))
    wd = [d(W[i], W[j]) for W in within for i in range(len(W)) for j in range(i + 1, len(W))]
    thr = float(np.percentile(wd, 95))
    rA = sorted(vecs, key=lambda k: d(vecs[k], VA))
    rB = sorted(vecs, key=lambda k: d(vecs[k], VB))
    top, dtop = rA[0], d(vecs[rA[0]], VA)
    conf = top in rB[:3]
    out = ["# Open-ended fingerprint comparison", "",
           f"Pre-registration: `analyses/fingerprint_prereg.md`. {len(texts)} candidate texts; Voynich half A "
           f"{len(va)} words, half B {len(vb)} words; windows of {WIN} words.", "",
           f"- Voynich half A vs half B distance: {d(VA, VB):.2f}",
           f"- Within-text 95th percentile (match threshold): {thr:.2f}",
           f"- Nearest to half A: **{top}** at {dtop:.2f}; nearest to half B: {rB[0]} at {d(vecs[rB[0]], VB):.2f}",
           f"- Confirmed on half B (top 3): **{'YES' if conf else 'NO'}**",
           f"- Close match: **{'YES' if conf and dtop <= thr else 'NO — nearest, but not a match'}**", "",
           "## Full ranking (distance to half A, then half B)", "", "| Rank | Candidate | A | B |", "|---|---|---|---|"]
    out += [f"| {i + 1} | {k} | {d(vecs[k], VA):.2f} | {d(vecs[k], VB):.2f} |" for i, k in enumerate(rA)]
    out += ["", "## Fingerprints", "", "| Text | " + " | ".join(FEATS) + " |", "|---" * (len(FEATS) + 1) + "|"]
    for name, v in [("VOYNICH half A", VA), ("VOYNICH half B", VB)] + [(k, vecs[k]) for k in rA[:8]] + \
            [(k, vecs[k]) for k in texts if k.endswith("| plain")]:
        out.append(f"| {name} | " + " | ".join(f"{x:.3f}" for x in v) + " |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "fingerprint_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
