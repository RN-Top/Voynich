#!/usr/bin/env python3
"""Does the entry repeat its name? Do bath pages open with names too?
(analyses/name_echo_prereg.md)

    python analyses/name_echo_test.py
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402
from fingerprint_test import MULTI  # noqa: E402

SEED, N = 20261218, 10000
G = re.compile(r"^(cth|ckh|cph|cfh|[ptkf])")


def read(section):
    meta, pagewords, first, later = {}, defaultdict(list), {}, []
    prev_end = True
    for line in open(ROOT / "Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            meta[h.group(1)] = (d.get("I"), d.get("L"))
            prev_end = True
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),(.)(\w+)>\s+(.*)", line)
        if not m:
            continue
        f, loc, text = m.group(1), m.group(4), m.group(5)
        ws = words_of(text)
        pagewords[f] += ws
        if not loc.startswith("P"):
            continue
        start = m.group(3) == "@" or prev_end
        prev_end = "<$>" in text
        if start and ws and meta.get(f, (None,))[0] == section:
            if f not in first:
                first[f] = ws[0]
            else:
                later.append((f, ws[0]))
    return meta, pagewords, first, later


def matched(items, pool_items, meta, score, rng, lower):
    slen = lambda w: len(MULTI.findall(w))
    pool = defaultdict(list)
    for f, w in pool_items:
        pool[(meta[f][1], slen(w))].append(score(f, w))
    use = [(f, w) for f, w in items if pool.get((meta[f][1], slen(w)))]
    obs = np.mean([score(f, w) for f, w in use])
    arr = {k: np.array(v) for k, v in pool.items()}
    keys = [(meta[f][1], slen(w)) for f, w in use]
    null = np.array([np.mean([arr[k][rng.integers(len(arr[k]))] for k in keys]) for _ in range(N)])
    p = (1 + ((null <= obs) if lower else (null >= obs)).sum()) / (N + 1)
    return obs, null.mean(), p, len(use)


def main():
    rng = np.random.default_rng(SEED)
    meta, pagewords, first, later = read("H")
    cnt = {f: Counter(ws) for f, ws in pagewords.items()}

    def echo(f, w):
        s = G.sub("", w)
        c = cnt[f][s] - (1 if s == w else 0)
        return c > 0
    r1 = matched(list(first.items()), later, meta, echo, rng, lower=False)
    echoed = [(f, w, G.sub("", w)) for f, w in first.items() if echo(f, w)]

    meta, pagewords, bfirst, blater = read("B")
    multi = {f for f, _ in blater}
    where = defaultdict(set)
    for f, ws in pagewords.items():
        for w in ws:
            where[w].add(f)
    recurs = lambda f, w: bool(where[w] - {f})
    r2 = matched([(f, w) for f, w in bfirst.items() if f in multi], blater, meta, recurs, rng, lower=True)
    ps = sorted([(r1[2], 1), (r2[2], 2)])
    holm, run = {}, 0
    for r, (p, k) in enumerate(ps):
        run = max(run, min(1, p * (2 - r)))
        holm[k] = run
    out = ["# Does the entry repeat its name? Do bath pages open with names too?", "",
           "Pre-registration: `analyses/name_echo_prereg.md`.", "",
           "| Test | Observed | Matched openers | n | p | Holm p | Pass |", "|---|---|---|---|---|---|---|",
           f"| 1. Plant head word's stem echoed on own page | {r1[0]:.3f} | {r1[1]:.3f} | {r1[3]} | {r1[2]:.4f} | {holm[1]:.4f} | {'yes' if holm[1] < 0.05 else 'no'} |",
           f"| 2. Bath page-first word recurs elsewhere | {r2[0]:.3f} | {r2[1]:.3f} | {r2[3]} | {r2[2]:.4f} | {holm[2]:.4f} | {'yes' if holm[2] < 0.05 else 'no'} |",
           "", f"**Decision: test 1 {'SUPPORTED' if holm[1] < 0.05 else 'NOT SUPPORTED'}; test 2 "
           f"{'SUPPORTED' if holm[2] < 0.05 else 'NOT SUPPORTED'}**", "",
           "Echoed head words (page: head word → stem found again on page): " +
           ", ".join(f"{f}: `{w}`→`{s}`" for f, w, s in echoed)]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "name_echo_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
