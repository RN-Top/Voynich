#!/usr/bin/env python3
"""Find and code the margin stars on the recipe pages (analyses/recipe_stars_prereg.md)."""
import subprocess
from pathlib import Path

import cv2
import numpy as np

PDF = "/mnt/user-data/uploads/Full_voynich__1.pdf"
RED_MIN = 0.12  # share of a star's pixels that are red paint; fixed after eye check


def page_img(n):
    p = Path(f"/tmp/st/p{n}-000.jpg")
    if not p.exists():
        subprocess.run(["pdfimages", "-f", str(n + 1), "-l", str(n + 1), "-j", PDF, f"/tmp/st/p{n}"], check=True)
    return cv2.imread(str(p))


def stars(im, recto):
    H, W = im.shape[:2]
    x0, x1 = (int(W * 0.07), int(W * 0.19)) if recto else (int(W * 0.04), int(W * 0.17))
    strip = im[int(H * 0.03):int(H * 0.92), x0:x1]
    lab = cv2.cvtColor(strip, cv2.COLOR_BGR2LAB).astype(int)
    L, a = lab[..., 0], lab[..., 1]
    red = a > 150
    ink = (L < 120) | red
    ink = cv2.morphologyEx(ink.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lbl, st, cen = cv2.connectedComponentsWithStats(ink)
    out = []
    for i in range(1, n):
        x, y, w, h, area = st[i]
        if 25 <= w <= 110 and 25 <= h <= 110 and area > 250:
            m = lbl == i
            out.append((y + h / 2 + int(H * 0.03), float(red[m].mean()), (x + x0, y + int(H * 0.03), w, h)))
    out.sort()
    return [(cy, r >= RED_MIN, r, box) for cy, r, box in out]
