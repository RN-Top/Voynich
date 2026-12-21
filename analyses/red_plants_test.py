#!/usr/bin/env python3
"""Do the red-painted plant pages form a group of their own? (analyses/red_plants_prereg.md)

    python analyses/red_plants_test.py /path/to/Full_voynich.pdf
"""
import itertools
import re
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import colour_test as C  # noqa: E402
import image_text_open_test as I  # noqa: E402
from plant_star_test import words_of  # noqa: E402

SEED, N, CUT = 20261220, 10000, 0.002


def red_share(im):
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(float)
    med = np.median(lab.reshape(-1, 3), 0)
    return ((lab[..., 1] - med[1]) > 12).mean()


def main(pdf):
    rng = np.random.default_rng(SEED)
    meta, words = {}, defaultdict(set)
    for line in open(ROOT / "Data/Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            meta[h.group(1)] = (d.get("I"), d.get("L"))
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if m:
            words[m.group(1)] |= set(words_of(m.group(4)))
    nums = C.image_numbers()
    pages = [f for f in sorted(nums, key=nums.get) if meta.get(f, (None,))[0] == "H" and meta[f][1] in ("A", "B") and words[f]]
    rs = np.array([red_share(I.load(pdf, nums[f])) for f in pages])
    red = rs >= CUT
    L = np.array([meta[f][1] for f in pages])
    n = len(pages)
    iu = np.triu_indices(n, 1)
    J = np.zeros((n, n))
    for i, j in itertools.combinations(range(n), 2):
        a, b = words[pages[i]], words[pages[j]]
        J[i, j] = len(a & b) / len(a | b)
    v = J[iu]
    same = (L[:, None] == L[None])[iu]

    def stat(r):
        rr = (r[:, None] & r[None])[iu]
        rn = (r[:, None] ^ r[None])[iu]
        return v[same & rr].mean() - v[same & rn].mean()
    obs = stat(red)
    groups = [np.where(L == g)[0] for g in ("A", "B")]
    null = np.empty(N)
    for k in range(N):
        r = red.copy()
        for g in groups:
            r[g] = r[rng.permutation(g)]
        null[k] = stat(r)
    p = (1 + (null >= obs).sum()) / (N + 1)
    out = ["# Do the red-painted plant pages form a group of their own?", "", "Pre-registration: `analyses/red_plants_prereg.md`.", "",
           f"Plant pages: {n} (A {int((L == 'A').sum())}, B {int((L == 'B').sum())}); red pages: {int(red.sum())} "
           f"(A {int((red & (L == 'A')).sum())}, B {int((red & (L == 'B')).sum())}).", "",
           f"Word overlap, same-language pairs: red–red {v[same & (red[:, None] & red[None])[iu]].mean():.4f}, "
           f"red–not-red {v[same & (red[:, None] ^ red[None])[iu]].mean():.4f}. Difference {obs:+.4f}; p = {p:.4f}.", "",
           f"**Decision: {'SUPPORTED' if p < 0.05 else 'NOT SUPPORTED'}**", "",
           "Red pages: " + ", ".join(f for f, r in zip(pages, red) if r)]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "red_plants_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main(sys.argv[1])
