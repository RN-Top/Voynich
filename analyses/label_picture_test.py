#!/usr/bin/env python3
"""Do pharmacy labels point to the right plant picture?
(analyses/label_picture_prereg.md)

    python analyses/label_picture_test.py sheets   # make lineup sheets
    python analyses/label_picture_test.py score    # score committed picks
"""
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
PDF = "/mnt/user-data/uploads/Full_voynich__1.pdf"
OUT = ROOT / "output" / "label_picture"
SEED = 20261219  # second run; first run invalid (see prereg)
# (id, pharmacy image no., crop y0,y1,x0,x1, label, target herbal pages)
ITEMS = [
    ("f89r2.10", 162, (255, 375, 1235, 1615), "shol", ["f8r", "f11r", "f28v"]),
    ("f89r2.19", 162, (420, 525, 1450, 1570), "cheody", ["f41v"]),
    ("f89v2.12", 163, (660, 1020, 285, 670), "chody", ["f5r"]),
    ("f99v.3", 176, (70, 330, 440, 630), "chy", ["f50v"]),
    ("f100r.5", 177, (100, 360, 930, 1230), "char", ["f36v"]),
    ("f102v2.3", 181, (280, 410, 330, 420), "oror", ["f15v"]),
    ("f102v2.4", 181, (250, 440, 450, 530), "chor", ["f19r", "f21r", "f52v"]),
    ("f102v2.11", 181, (410, 530, 455, 625), "cheor", ["f90v1"]),
]
EXCLUDE = {"f95v2"}


def img(n):
    p = Path(f"/tmp/lp/n{n}-000.jpg")
    if not p.exists():
        Path("/tmp/lp").mkdir(exist_ok=True)
        subprocess.run(["pdfimages", "-f", str(n + 1), "-l", str(n + 1), "-j", PDF, f"/tmp/lp/n{n}"], check=True)
    return cv2.imread(str(p))


def herbal_images():
    sec = {}
    for line in open(ROOT / "Data" / "Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f\w+)>\s+<!(.*)>", line)
        if h:
            m = re.search(r"\$I=(\w)", h.group(2))
            sec[h.group(1)] = m.group(1) if m else "?"
    out = {"f90v1": 166}
    for row in csv.reader(open(ROOT / "Data" / "yale_ms408_images.csv")):
        if row and row[0].isdigit() and re.fullmatch(r"\d+[rv]", row[1]) and sec.get("f" + row[1]) == "H":
            out["f" + row[1]] = int(row[0])
    return out


def fit(im, h):
    return cv2.resize(im, (max(1, int(im.shape[1] * h / im.shape[0])), h), interpolation=cv2.INTER_AREA)


def sheets():
    rng = np.random.default_rng(SEED)
    H = herbal_images()
    alltargets = {p for it in ITEMS for p in it[4]} | EXCLUDE
    pool = sorted(p for p in H if p not in alltargets)
    OUT.mkdir(parents=True, exist_ok=True)
    key = {}
    for k, (iid, n, (y0, y1, x0, x1), lab, tg) in enumerate(ITEMS, 1):
        dec = list(rng.choice(pool, 4 - len(tg), replace=False))
        opts = list(tg) + dec
        opts = [opts[i] for i in rng.permutation(4)]
        key[f"sheet{k}"] = {"item": iid, "label": lab, "options": dict(zip("ABCD", opts)), "targets": tg}
        crop = fit(img(n)[y0:y1, x0:x1], 500)
        thumbs = []
        for L, p in zip("ABCD", opts):
            t = fit(img(H[p]), 500).copy()
            hh, ww = t.shape[:2]  # cover the page corners, where folio numbers are written
            t[: int(hh * 0.13), int(ww * 0.70):] = 255
            t[int(hh * 0.91):, int(ww * 0.75):] = 255
            t = cv2.copyMakeBorder(t, 60, 10, 10, 10, cv2.BORDER_CONSTANT, value=(255, 255, 255))
            cv2.putText(t, L, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (0, 0, 200), 3)
            thumbs.append(t)
        crop = cv2.copyMakeBorder(crop, 60, 10, 10, 40, cv2.BORDER_CONSTANT, value=(255, 255, 255))
        cv2.putText(crop, "item", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.4, (0, 0, 0), 3)
        h = max(x.shape[0] for x in [crop] + thumbs)
        row = [cv2.copyMakeBorder(x, 0, h - x.shape[0], 0, 0, cv2.BORDER_CONSTANT, value=(255, 255, 255))
               for x in [crop] + thumbs]
        cv2.imwrite(str(OUT / f"sheet{k}.jpg"), np.hstack(row))
    Path("/tmp/lp/key.json").write_text(json.dumps(key, indent=1))  # kept out of the repo until picks are committed
    print("sheets made:", len(ITEMS))


def score():
    key = json.loads((OUT / "key.json").read_text())
    picks = json.loads((OUT / "picks.json").read_text())
    probs, hits, rows = [], 0, []
    for s, k in key.items():
        if s not in picks:  # sheet not judged (see prereg)
            continue
        p = len(k["targets"]) / 4
        chosen = k["options"][picks[s]]
        hit = chosen in k["targets"]
        hits += hit
        probs.append(p)
        rows.append(f"| {k['item']} | {k['label']} | {', '.join(k['targets'])} | {picks[s]} = {chosen} | {p:.2f} | {'yes' if hit else 'no'} |")
    dist = np.array([1.0])
    for p in probs:
        dist = np.convolve(dist, [1 - p, p])
    pval = dist[hits:].sum()
    out = ["# Do pharmacy labels point to the right plant picture?", "",
           "Pre-registration: `analyses/label_picture_prereg.md`. Sheets: `output/label_picture/`.", "",
           "| Pharmacy item | Label | Target herbal page(s) | Pick | Chance | Hit |", "|---|---|---|---|---|---|"] + rows
    out += ["", f"Hits: {hits} of {len(probs)}. Expected by chance: {sum(probs):.2f}. p = {pval:.3f}", "",
            f"**Decision: {'SUPPORTED' if pval < 0.05 else 'NOT SUPPORTED'}**"]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "label_picture_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    {"sheets": sheets, "score": score}[sys.argv[1]]()
