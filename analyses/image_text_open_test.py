#!/usr/bin/env python3
"""Open-ended picture-text search (analyses/image_text_open_prereg.md)

    python analyses/image_text_open_test.py path/to/Full_voynich.pdf
"""
import re
import sys
from collections import Counter
from pathlib import Path

import cv2
import numpy as np
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of, CORPUS_PATH  # noqa: E402
import colour_test as C  # noqa: E402

SEED, N = 20261217, 10_000
IMG = ["red", "brown/yellow", "green", "blue", "purple", "coverage", "v-centre", "height", "width",
       "root weight", "blue blobs", "green blobs", "L-R imbalance", "detail"]
SIGNS = ["ch", "sh", "e", "a", "o", "y", "d", "l", "r", "s", "k", "t", "p", "f"]
TXT = ["word length", "type/token", "qo- words", "-y words", "-dy words", "-n words"] + [f"sign {s}" for s in SIGNS]
UNIT = re.compile(r"cth|ckh|cph|cfh|ch|sh|.")


def load(pdf, n):
    C.profile(pdf, n)  # renders into the cache
    f = next(C.CACHE.glob(f"p{n}-*.jpg"))
    im = cv2.imread(str(f))
    im = im[int(im.shape[0] * 0.12):]
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    v, s = hsv[..., 2] / 255, hsv[..., 1] / 255
    ys, xs = np.where((v < 0.95) | (s > 0.05))
    im = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    r, c = np.where((g > 60).mean(1) > 0.5)[0], np.where((g > 60).mean(0) > 0.5)[0]
    return im[r.min():r.max() + 1, c.min():c.max() + 1]


def img_features(im):
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(float)
    med = np.median(lab.reshape(-1, 3), 0)
    m = (np.hypot(lab[..., 1] - med[1], lab[..., 2] - med[2]) > 12) & (lab[..., 0] * 100 / 255 > 40)
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)[..., 0].astype(int) * 2
    hp = h[m]
    t = max(1, hp.size)
    sh = [np.sum((hp < 25) | (hp >= 330)) / t, np.sum((hp >= 25) & (hp < 70)) / t,
          np.sum((hp >= 70) & (hp < 180)) / t, np.sum((hp >= 180) & (hp < 270)) / t,
          np.sum((hp >= 270) & (hp < 330)) / t]
    H, W = m.shape
    ys, xs = np.where(m)
    if ys.size == 0:
        return [0] * 14
    y0, y1 = ys.min(), ys.max()
    root = np.mean(ys >= y1 - (y1 - y0) / 4)

    def blobs(mask):
        n, _, st, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8))
        return int(np.sum(st[1:, cv2.CC_STAT_AREA] >= 10))
    blue = m & (h >= 180) & (h < 270)
    green = m & (h >= 70) & (h < 180)
    cx = (xs.min() + xs.max()) / 2
    imb = abs(np.sum(xs < cx) - np.sum(xs >= cx)) / ys.size
    edges = cv2.Canny(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), 60, 150) > 0
    detail = edges[cv2.dilate(m.astype(np.uint8), np.ones((3, 3))) > 0].mean()
    return sh + [m.mean(), ys.mean() / H, (y1 - y0) / H, (xs.max() - xs.min()) / W, root,
                 blobs(blue), blobs(green), imb, detail]


def txt_features(ws):
    units = [u for w in ws for u in UNIT.findall(w)]
    cu = Counter(units)
    n, nu = len(ws), max(1, len(units))
    return [np.mean([len(UNIT.findall(w)) for w in ws]), len(set(ws)) / n,
            sum(w.startswith("qo") for w in ws) / n, sum(w.endswith("y") for w in ws) / n,
            sum(w.endswith("dy") for w in ws) / n, sum(w.endswith("n") for w in ws) / n] + \
           [cu[s] / nu for s in SIGNS]


def pages_text():
    section, meta, text, order = {}, {}, {}, []
    for line in open(CORPUS_PATH, encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            d = dict(re.findall(r"\$(\w)=(\w+)", h.group(2)))
            section[h.group(1)] = d.get("I")
            meta[h.group(1)] = (d.get("L", "?"), d.get("H", "?"))
            continue
        m = re.match(r"<(f[^.]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if m and section.get(m.group(1)) == "H" and m.group(3).startswith("P"):
            f = m.group(1)
            if f not in text:
                order.append(f)
                text[f] = []
            text[f] += words_of(m.group(4))
    return order, text, meta


def residual(x, meta, pages):
    keys = sorted({meta[p] for p in pages})
    X = np.array([[1.0] + [float(meta[p][0] == k) for k in sorted({meta[q][0] for q in pages})][1:] +
                  [float(meta[p][1] == k) for k in sorted({meta[q][1] for q in pages})][1:] for p in pages])
    beta, *_ = np.linalg.lstsq(X, x, rcond=None)
    return x - X @ beta


def main(pdf):
    order, text, meta = pages_text()
    imgs = C.image_numbers()
    pages = [f for f in order if f in imgs and len(text[f]) >= 20]
    I = np.array([img_features(load(pdf, imgs[f])) for f in pages], float)
    T = np.array([txt_features(text[f]) for f in pages], float)
    disc, conf = np.arange(0, len(pages), 2), np.arange(1, len(pages), 2)
    pairs = []
    for i in range(len(IMG)):
        for j in range(len(TXT)):
            r = spearmanr(I[disc, i], T[disc, j]).correlation
            pairs.append((0 if np.isnan(r) else r, i, j))
    top = sorted(pairs, key=lambda x: -abs(x[0]))[:10]
    res = []
    for r, i, j in top:
        rc, p2 = spearmanr(I[conf, i], T[conf, j])
        p1 = p2 / 2 if np.sign(rc) == np.sign(r) else 1 - p2 / 2
        res.append([r, i, j, rc, p1])
    order_p = sorted(range(10), key=lambda k: res[k][4])
    run = 0
    for k, idx in enumerate(order_p):
        run = max(run, min(1, (10 - k) * res[idx][4]))
        res[idx].append(run)
    rng = np.random.default_rng(SEED)
    out = ["# Open-ended picture-text search", "",
           f"Pre-registration: `analyses/image_text_open_prereg.md`. {len(pages)} herbal pages "
           f"({len(disc)} discovery, {len(conf)} confirmation); 280 pairs searched.", "",
           "| Picture feature | Text feature | r (discovery) | r (confirmation) | p | p (Holm) | Confirmed | After scribe/dialect removed |",
           "|---|---|---|---|---|---|---|---|"]
    for r, i, j, rc, p1, ph in res:
        extra = "—"
        if ph < 0.01:
            a, b = residual(I[:, i], meta, pages), residual(T[:, j], meta, pages)
            obs = spearmanr(a, b).correlation
            null = np.array([spearmanr(a, rng.permutation(b)).correlation for _ in range(N)])
            pp = (np.sum(np.abs(null) >= abs(obs)) + 1) / (N + 1)
            extra = f"r = {obs:+.2f}, p = {pp:.3g} → {'NEW LINK' if pp < 0.01 else 'scribe/dialect effect'}"
        out.append(f"| {IMG[i]} | {TXT[j]} | {r:+.2f} | {rc:+.2f} | {p1:.3g} | {ph:.3g} | "
                   f"{'YES' if ph < 0.01 else 'no'} | {extra} |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "image_text_open_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main(sys.argv[1])
