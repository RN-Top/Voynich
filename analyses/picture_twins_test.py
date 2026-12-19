#!/usr/bin/env python3
"""Picture twins across the whole book (analyses/picture_twins_prereg.md)

    python analyses/picture_twins_test.py /path/to/Full_voynich.pdf
"""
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

SEED, N, MINW = 20261218, 2000, 30


def extra(im):
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(float)
    med = np.median(lab.reshape(-1, 3), 0)
    m = (np.hypot(lab[..., 1] - med[1], lab[..., 2] - med[2]) > 12) & (lab[..., 0] * 100 / 255 > 40)
    H, W = m.shape
    grid = [m[i * H // 4:(i + 1) * H // 4, j * W // 4:(j + 1) * W // 4].mean() for i in range(4) for j in range(4)]
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)[..., 0].astype(int)[m] * 2
    hist = np.histogram(h, bins=8, range=(0, 360))[0] / max(1, h.size)
    return grid + list(hist)


def text_meta():
    sec, lang, words = {}, {}, defaultdict(set)
    for line in open(I.CORPUS_PATH, encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            sec[h.group(1)], lang[h.group(1)] = d.get("I", "?"), d.get("L", "?")
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if m:
            words[m.group(1)] |= set(words_of(m.group(4)))
    count = defaultdict(int)
    for line in open(I.CORPUS_PATH, encoding="utf-8", errors="ignore"):
        m = re.match(r"<(f[^.]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if m:
            count[m.group(1)] += len(words_of(m.group(4)))
    return sec, lang, words, count


def leaf(f):
    return int(re.match(r"f(\d+)", f).group(1))


def main(pdf):
    rng = np.random.default_rng(SEED)
    sec, lang, words, count = text_meta()
    nums = C.image_numbers()
    pages = [f for f in sorted(nums, key=nums.get) if count.get(f, 0) >= MINW]
    X = []
    for f in pages:
        im = I.load(pdf, nums[f])
        X.append(list(I.img_features(im)) + extra(im))
    X = np.array(X, float)
    X = (X - X.mean(0)) / np.where(X.std(0) > 0, X.std(0), 1)
    D = np.linalg.norm(X[:, None] - X[None], axis=2)
    n = len(pages)
    L = np.array([leaf(f) for f in pages])
    far = np.abs(L[:, None] - L[None]) > 1
    twin = [int(np.argmin(np.where(far[i], D[i], np.inf))) for i in range(n)]
    jac = lambda a, b: len(words[a] & words[b]) / len(words[a] | words[b])
    obs = np.mean([jac(pages[i], pages[twin[i]]) for i in range(n)])
    strata = defaultdict(list)
    for j, f in enumerate(pages):
        strata[(sec[f], lang[f])].append(j)
    null = []
    for _ in range(N):
        s = []
        for i in range(n):
            t = pages[twin[i]]
            cand = [j for j in strata[(sec[t], lang[t])] if far[i, j]]
            s.append(jac(pages[i], pages[rng.choice(cand)]))
        null.append(np.mean(s))
    null = np.array(null)
    p = (1 + (null >= obs).sum()) / (N + 1)
    cross = sum(sec[pages[i]] != sec[pages[twin[i]]] for i in range(n))
    out = ["# Picture twins across the whole book", "", "Pre-registration: `analyses/picture_twins_prereg.md`.", "",
           f"Pages: {n} (single-page images with at least {MINW} words).", "",
           "| | Word overlap with twin |", "|---|---|",
           f"| Picture twins | {obs:.4f} |", f"| Chance (same section and dialect as twin) | {null.mean():.4f} |",
           f"| p | {p:.4f} |", "", f"**Decision: {'SUPPORTED' if p < 0.05 else 'NOT SUPPORTED'}**", "",
           "## Leads only (no decision)", "",
           f"Twins in a different section from their page: {cross} of {n}.", "",
           "| Page | Twin | Sections | Picture distance | Word overlap |", "|---|---|---|---|---|"]
    pairs = sorted({tuple(sorted((i, twin[i]))) for i in range(n)}, key=lambda ij: D[ij])
    for i, j in pairs[:15]:
        a, b = pages[i], pages[j]
        out.append(f"| {a} | {b} | {sec[a]}/{sec[b]} | {D[i, j]:.2f} | {jac(a, b):.3f} |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "picture_twins_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main(sys.argv[1])
