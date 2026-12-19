#!/usr/bin/env python3
"""Are the Voynich plant words built like Hildegard's secret plant names?
(analyses/hildegard_prereg.md)

    python analyses/hildegard_test.py
"""
import csv
import itertools
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402
from fingerprint_test import MULTI  # noqa: E402

SEED, N = 20261218, 10000
GALLOWS = {"p", "t", "k", "f", "cth", "ckh", "cph", "cfh"}


def share(words, part):
    keys = Counter(part(w) for w in words if part(w) is not None)
    n = sum(keys.values())
    return sum(c * (c - 1) / 2 for c in keys.values()) / (n * (n - 1) / 2)


end2 = lambda w: tuple(w[-2:]) if len(w) >= 2 else None


def beg2(w):
    w = w[1:] if w and w[0] in GALLOWS else w
    return tuple(w[:2]) if len(w) >= 2 else None


def ref_key(r):
    a, b = r.split(",")
    return int(a), int(b)


def hildegard():
    rows = list(csv.DictReader(open(ROOT / "Data/reference/lingua_ignota_roth.tsv", encoding="utf-8"), delimiter="\t"))
    plant, other = [], []
    for r in rows:
        w = r["lingua_ignota"].split("/")[0].strip().split()[0].lower()
        (plant if (401, 18) <= ref_key(r["ref"]) <= (403, 66) else other).append(tuple(w))
    return plant, other


def voynich():
    sec, plant, comp, seen = {}, [], [], set()
    prev_end = True
    for line in open(ROOT / "Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            sec[h.group(1)] = dict(re.findall(r"\$(\w)=(\w+)", h.group(2))).get("I")
            prev_end = True
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),(.)(\w+)>\s+(.*)", line)
        if not m or not m.group(4).startswith("P"):
            continue
        f, text = m.group(1), m.group(5)
        start = m.group(3) == "@" or prev_end
        prev_end = "<$>" in text
        ws = words_of(text)
        if not start or not ws:
            continue
        w = tuple(MULTI.findall(ws[0]))
        if sec.get(f) == "H" and f not in seen:
            plant.append(w)
            seen.add(f)
        else:
            comp.append(w)
    return plant, comp


def perm(plant, pool, part, rng):
    obs = share(plant, part)
    null = np.array([share([pool[i] for i in rng.choice(len(pool), len(plant), replace=False)], part)
                     for _ in range(N)])
    return obs, null.mean(), (1 + (null >= obs).sum()) / (N + 1)


def main():
    rng = np.random.default_rng(SEED)
    hp, ho = hildegard()
    hc = perm(hp, hp + ho, end2, rng)
    vp, vc = voynich()
    r1 = perm(vp, vc, end2, rng)
    r2 = perm(vp, vc, beg2, rng)
    ps = sorted([(r1[2], 1), (r2[2], 2)])
    holm, run = {}, 0
    for r, (p, k) in enumerate(ps):
        run = max(run, min(1, p * (2 - r)))
        holm[k] = run
    ctrl_ok = hc[2] < 0.05
    ok = ctrl_ok and min(holm.values()) < 0.05
    top = Counter("".join(end2(w)) for w in hp if end2(w)).most_common(5)
    vtop_e = Counter("".join(end2(w)) for w in vp if end2(w)).most_common(5)
    vtop_b = Counter("".join(beg2(w)) for w in vp if beg2(w)).most_common(5)
    out = ["# Are the Voynich plant words built like Hildegard's secret plant names?", "",
           "Pre-registration: `analyses/hildegard_prereg.md`.", "",
           "## Positive control: Hildegard", "",
           f"Plant words {len(hp)}, other words {len(ho)}. Ending share: plants {hc[0]:.4f} vs random {hc[1]:.4f}, "
           f"p = {hc[2]:.4f} → {'method works' if ctrl_ok else 'method too weak'}.",
           "Most common plant endings: " + ", ".join(f"`-{e}` ({c})" for e, c in top), "",
           "## Voynich", "",
           f"Herbal opening words {len(vp)}; other paragraph openers {len(vc)}.", "",
           "| Test | Plant words | Other openers | p | Holm p | Pass |", "|---|---|---|---|---|---|"]
    for k, nm, r in ((1, "1. Shared endings", r1), (2, "2. Shared beginnings", r2)):
        out.append(f"| {nm} | {r[0]:.4f} | {r[1]:.4f} | {r[2]:.4f} | {holm[k]:.4f} | {'yes' if holm[k] < 0.05 else 'no'} |")
    out += ["", f"**Decision: {'SUPPORTED' if ok else 'NOT SUPPORTED'}**", "",
            "Most common endings in herbal opening words: " + ", ".join(f"`-{e}` ({c})" for e, c in vtop_e),
            "Most common beginnings (gallows dropped): " + ", ".join(f"`{b}-` ({c})" for b, c in vtop_b)]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "hildegard_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
