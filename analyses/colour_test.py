#!/usr/bin/env python3
"""Colour of the plant drawings vs the text (analyses/colour_prereg.md)

    python analyses/colour_test.py path/to/Full_voynich.pdf
"""
import csv
import itertools
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of, chunks, show, CORPUS_PATH, RARE_TYPES  # noqa: E402
from parser import parse_zl3b  # noqa: E402

SEED, N = 20261217, 10_000
KOA, POC = ["f3v", "f6v", "f13v"], ["f16r", "f19v", "f27v"]
CACHE = Path("/tmp/voynich_colour_cache")


def openings():
    section = parse_zl3b(CORPUS_PATH).groupby("folio")["section"].first().to_dict()
    types, op = set(), {}
    for line in open(CORPUS_PATH, encoding="utf-8", errors="ignore"):
        m = re.match(r"<(f[^.]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if not m:
            continue
        f, code, ws = m.group(1), m.group(3), words_of(m.group(4))
        types.update(ws)
        if code.startswith("P") and section.get(f) == "Herbal" and f not in op and ws:
            op[f] = ws[0]
    freq = defaultdict(int)
    for w in types:
        for c in chunks(w):
            freq[c] += 1
    return op, {f: {c for c in chunks(w) if freq[c] < RARE_TYPES} for f, w in op.items()}


def image_numbers():
    out = {}
    for row in csv.reader(open(ROOT / "Data" / "yale_ms408_images.csv")):
        if row and row[0].isdigit() and re.fullmatch(r"\d+[rv]\d?", row[1]):
            out["f" + row[1]] = int(row[0])
    return out


def profile(pdf, n):
    CACHE.mkdir(exist_ok=True)
    stem = CACHE / f"p{n}"
    jpg = Path(f"{stem}-{n + 1:03d}.jpg")
    if not jpg.exists():
        subprocess.run(["pdftoppm", "-f", str(n + 1), "-l", str(n + 1), "-r", "50", "-jpeg", pdf, str(stem)],
                       check=True)
        jpg = next(CACHE.glob(f"p{n}-*.jpg"))
    img = cv2.imread(str(jpg))
    img = img[int(img.shape[0] * 0.12):]
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[..., 0].astype(int) * 2, hsv[..., 1] / 255, hsv[..., 2] / 255
    notwhite = (v < 0.95) | (s > 0.05)
    ys, xs = np.where(notwhite)
    sl = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
    h, s, v = h[sl], s[sl], v[sl]
    paint = (s >= 0.30) & (v >= 0.20)
    hp = h[paint]
    tot = max(1, hp.size)
    red = np.sum((hp < 30) | (hp >= 330)) / tot
    yel = np.sum((hp >= 30) & (hp < 70)) / tot
    grn = np.sum((hp >= 70) & (hp < 180)) / tot
    blu = np.sum((hp >= 180) & (hp < 270)) / tot
    return np.array([red, yel, grn, blu, paint.mean()])


def main(pdf):
    op, rare = openings()
    imgs = image_numbers()
    pages = [f for f in op if f in imgs]
    P = {f: profile(pdf, imgs[f]) for f in pages}
    M = np.array([P[f] for f in pages])
    idx = {f: i for i, f in enumerate(pages)}
    D = np.linalg.norm(M[:, None, :] - M[None, :, :], axis=2)
    rng = np.random.default_rng(SEED)

    def within(groups):
        return np.mean([D[idx[a], idx[b]] for g in groups for a, b in itertools.combinations(g, 2)])
    groups = [[f for f in KOA if f in idx], [f for f in POC if f in idx]]
    t1 = within(groups)
    null1 = []
    for _ in range(N):
        pick = rng.choice(len(pages), 6, replace=False)
        null1.append(within([[pages[i] for i in pick[:3]], [pages[i] for i in pick[3:]]]))
    null1 = np.array(null1)
    p1 = (np.sum(null1 <= t1) + 1) / (N + 1)
    n = len(pages)
    link = np.array([[bool(rare[a] & rare[b]) if a != b else False for b in pages] for a in pages])
    iu = np.triu_indices(n, 1)
    L = link[iu]

    def diff(Dm):
        d = Dm[iu]
        return d[L].mean() - d[~L].mean()
    t2 = diff(D)
    null2 = []
    for _ in range(N):
        perm = rng.permutation(n)
        null2.append(diff(D[np.ix_(perm, perm)]))
    null2 = np.array(null2)
    p2 = (np.sum(null2 <= t2) + 1) / (N + 1)
    ps = sorted([(p1, 0), (p2, 1)])
    holm = [0, 0]
    run = 0
    for k, (p, i) in enumerate(ps):
        run = max(run, min(1, (2 - k) * p))
        holm[i] = run
    v = lambda q: "SUPPORTED" if q < 0.01 else "NOT SUPPORTED"
    out = ["# Colour of the plant drawings vs the text", "",
           f"Pre-registration: `analyses/colour_prereg.md`. {n} herbal pages measured; {int(L.sum())} of "
           f"{L.size} page pairs have linked opening words.", "",
           "| Test | Observed | Chance (mean) | p | p (Holm) | Result |", "|---|---|---|---|---|---|",
           f"| 1 Star groups painted alike (mean distance within koa, poc) | {t1:.3f} | {null1.mean():.3f} | {p1:.3g} | {holm[0]:.3g} | {v(holm[0])} |",
           f"| 2 Linked pages painted alike (distance linked − unlinked) | {t2:+.4f} | {null2.mean():+.4f} | {p2:.3g} | {holm[1]:.3g} | {v(holm[1])} |",
           "", "## Profiles (shares of painted pixels; last column = painted share of the scan)", "",
           "| Page | Opening word | Red/brown | Yellow/tan | Green | Blue | Painted |", "|---|---|---|---|---|---|---|"]
    for f in pages:
        r = P[f]
        tag = " (koa)" if f in KOA else " (poc)" if f in POC else ""
        out.append(f"| {f}{tag} | {show(op[f])} | {r[0]:.2f} | {r[1]:.2f} | {r[2]:.2f} | {r[3]:.2f} | {r[4]:.3f} |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "colour_report.md").write_text(rep, encoding="utf-8")
    print("\n".join(out[:12]))


if __name__ == "__main__":
    main(sys.argv[1])
