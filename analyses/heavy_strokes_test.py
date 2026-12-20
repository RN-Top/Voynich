#!/usr/bin/env python3
"""Do heavy strokes set the star-linked plant pages apart? (analyses/heavy_strokes_prereg.md)

    python analyses/heavy_strokes_test.py /path/to/Full_voynich.pdf
"""
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import colour_test as C  # noqa: E402
import image_text_open_test as I  # noqa: E402
from picture_twins_test import text_meta  # noqa: E402

SEED, N = 20261219, 10000
STAR = ["f3v", "f6v", "f9r", "f13v", "f16r", "f19v", "f23r", "f27v", "f30v", "f37r", "f52r", "f56r"]


def heavy_share(im):
    im = cv2.resize(im, (int(im.shape[1] * 1000 / im.shape[0]), 1000), interpolation=cv2.INTER_AREA)
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(float)
    med = np.median(lab.reshape(-1, 3), 0)
    chroma = np.hypot(lab[..., 1] - med[1], lab[..., 2] - med[2])
    L = lab[..., 0]
    ink = (chroma <= 12) & (L < 0.6 * med[0])
    return ((ink & (L < 0.35 * med[0])).sum() / max(1, ink.sum()))


def main(pdf):
    rng = np.random.default_rng(SEED)
    sec, lang, _, _ = text_meta()
    nums = C.image_numbers()
    pages = [f for f in sorted(nums, key=nums.get) if sec.get(f) == "H"]
    h = np.array([heavy_share(I.load(pdf, nums[f])) for f in pages])
    star = np.array([f in STAR for f in pages])
    assert star.sum() == 12, star.sum()
    L = np.array([lang.get(f) for f in pages])
    stat = lambda s: h[s].mean() - h[~s].mean()
    obs = stat(star)
    null = np.empty(N)
    for k in range(N):
        s = star.copy()
        for g in set(L):
            idx = np.where(L == g)[0]
            s[idx] = s[rng.permutation(idx)]
        null[k] = stat(s)
    p = (1 + (np.abs(null) >= abs(obs)).sum()) / (N + 1)
    out = ["# Do heavy strokes set the star-linked plant pages apart?", "", "Pre-registration: `analyses/heavy_strokes_prereg.md`.", "",
           f"Herbal pages: {len(pages)} (12 star-linked).", "",
           f"| | Heavy share of ink |", "|---|---|",
           f"| Star-linked pages | {h[star].mean():.3f} |", f"| Other herbal pages | {h[~star].mean():.3f} |", "",
           f"Difference {obs:+.3f}; two-sided p = {p:.4f}.", "",
           f"**Decision: {'SUPPORTED' if p < 0.05 else 'NOT SUPPORTED'}**", "",
           "Star-linked pages: " + ", ".join(f"{f} {h[pages.index(f)]:.3f}" for f in STAR)]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "heavy_strokes_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main(sys.argv[1])
