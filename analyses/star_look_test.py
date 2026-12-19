#!/usr/bin/env python3
"""Do plants that share a star word look alike? (analyses/star_look_prereg.md)

    python analyses/star_look_test.py /path/to/Full_voynich.pdf
"""
import itertools
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import colour_test as C  # noqa: E402
import image_text_open_test as I  # noqa: E402
from picture_twins_test import extra, text_meta  # noqa: E402

SEED, N = 20261218, 10000
T1 = {"okoaly": ["f3v", "f6v", "f13v"], "opocphor": ["f16r", "f19v", "f27v"],
      "o@167olchc@133hy": ["f30v", "f56r"]}
T2 = {"f68r1": ["f3v", "f6v", "f9r", "f13v", "f37r", "f52r"],
      "f68r2": ["f16r", "f19v", "f23r", "f27v", "f30v", "f56r"]}
NAMES = I.IMG + [f"grid {i}{j}" for i in range(4) for j in range(4)] + [f"hue {k * 45}-{k * 45 + 45}" for k in range(8)]


def mean_within(groups, idx, D):
    d = [D[idx[a], idx[b]] for g in groups for a, b in itertools.combinations(g, 2)]
    return np.mean(d)


def test(groups, pages, idx, D, lang, rng):
    obs = mean_within(groups.values(), idx, D)
    members = sorted({p for g in groups.values() for p in g})
    pool = {L: [p for p in pages if lang[p] == L] for L in set(lang[p] for p in pages)}
    null = np.empty(N)
    for k in range(N):
        sub, used = {}, set()
        for m in members:
            c = [p for p in pool[lang[m]] if p not in used]
            sub[m] = c[rng.integers(len(c))]
            used.add(sub[m])
        null[k] = mean_within([[sub[m] for m in g] for g in groups.values()], idx, D)
    return obs, null.mean(), (1 + (null <= obs).sum()) / (N + 1)


def main(pdf):
    rng = np.random.default_rng(SEED)
    sec, lang, _, _ = text_meta()
    nums = C.image_numbers()
    pages = [f for f in sorted(nums, key=nums.get) if sec.get(f) == "H"]
    X = []
    for f in pages:
        im = I.load(pdf, nums[f])
        X.append(list(I.img_features(im)) + extra(im))
    X = np.array(X, float)
    X = (X - X.mean(0)) / np.where(X.std(0) > 0, X.std(0), 1)
    D = np.linalg.norm(X[:, None] - X[None], axis=2)
    idx = {p: i for i, p in enumerate(pages)}
    missing = [p for g in list(T1.values()) + list(T2.values()) for p in g if p not in idx]
    assert not missing, missing
    r1 = test(T1, pages, idx, D, lang, rng)
    r2 = test(T2, pages, idx, D, lang, rng)
    ps = sorted([(r1[2], 1), (r2[2], 2)])
    holm, run = {}, 0
    for r, (p, k) in enumerate(ps):
        run = max(run, min(1, p * (2 - r)))
        holm[k] = run
    out = ["# Do plants that share a star word look alike?", "",
           "Pre-registration: `analyses/star_look_prereg.md`.", "",
           f"Herbal pages with single-page images: {len(pages)}. Typical distance between any two: "
           f"{D[np.triu_indices(len(pages), 1)].mean():.2f}.", "",
           "| Test | Mean distance within groups | Chance | p | Holm p | Pass |", "|---|---|---|---|---|---|"]
    for k, nm, r in ((1, "1. Same star label", r1), (2, "2. Same star page", r2)):
        out.append(f"| {nm} | {r[0]:.2f} | {r[1]:.2f} | {r[2]:.4f} | {holm[k]:.4f} | {'yes' if holm[k] < 0.05 else 'no'} |")
    ok = min(holm.values()) < 0.05
    out += ["", f"**Decision: {'SUPPORTED' if ok else 'NOT SUPPORTED'}**", "", "## Groups (no decision)", "",
            "| Group | Pages | Mean distance | Most shared picture traits (group mean, in SDs) |", "|---|---|---|---|"]
    for name, g in list(T1.items()) + list(T2.items()):
        md = mean_within([g], idx, D)
        m = X[[idx[p] for p in g]].mean(0)
        top = np.argsort(-np.abs(m))[:3]
        out.append(f"| `{name}` | {', '.join(g)} | {md:.2f} | " +
                   ", ".join(f"{NAMES[t]} {m[t]:+.1f}" for t in top) + " |")
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "star_look_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main(sys.argv[1])
