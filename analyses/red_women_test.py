#!/usr/bin/env python3
"""Is red paint concentrated on the pages with women? (analyses/red_women_prereg.md)

    python analyses/red_women_test.py /path/to/Full_voynich.pdf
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

SEED, N = 20261220, 10000


def red_share(im):
    im = cv2.resize(im, (int(im.shape[1] * 1000 / im.shape[0]), 1000), interpolation=cv2.INTER_AREA)
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[..., 0].astype(int) * 2, hsv[..., 1] / 255, hsv[..., 2] / 255
    return (((h < 15) | (h > 345)) & (s >= 0.35) & (v >= 0.25)).mean()


def main(pdf):
    rng = np.random.default_rng(SEED)
    sec, _, _, _ = text_meta()
    nums = C.image_numbers()
    pages = [f for f in sorted(nums, key=nums.get) if sec.get(f)]
    r = np.array([red_share(I.load(pdf, nums[f])) for f in pages])
    w = np.array([sec[f] in ("B", "Z") for f in pages])
    stat = lambda m: r[m].mean() - r[~m].mean()
    obs = stat(w)
    null = np.array([stat(rng.permutation(w)) for _ in range(N)])
    p = (1 + (null >= obs).sum()) / (N + 1)
    out = ["# Is red paint concentrated on the pages with women?", "", "Pre-registration: `analyses/red_women_prereg.md`.", "",
           f"Pages: {len(pages)} ({w.sum()} with women).", "", "| Pages | Mean red share |", "|---|---|",
           f"| With women (bath, zodiac) | {r[w].mean():.4f} |", f"| Other pages | {r[~w].mean():.4f} |", "",
           f"Difference {obs:+.4f}; p = {p:.4f}.", "", f"**Decision: {'SUPPORTED' if p < 0.05 else 'NOT SUPPORTED'}**", "",
           "## By section (description only)", "", "| Section | Pages | Mean red share |", "|---|---|---|"]
    for s in sorted(set(sec[f] for f in pages)):
        m = np.array([sec[f] == s for f in pages])
        out.append(f"| {s} | {m.sum()} | {r[m].mean():.4f} |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "red_women_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main(sys.argv[1])
