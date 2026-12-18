#!/usr/bin/env python3
"""Medical vs non-medical Middle English (analyses/medical_group_prereg.md)

    python analyses/medical_group_test.py
"""
import itertools
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import fingerprint_test as F  # noqa: E402
import fingerprint2_test as G  # noqa: E402
import merge_doubles_test as MD  # noqa: E402

MED = ["me_med_arderne_fistula", "me_med_quinte_essence", "me_med_secreta_secretorum", "me_med_cookery_books"]
NON = ["me_non_brut_chronicle", "me_non_gesta_romanorum", "me_non_wyclif_sermons", "me_non_alphabet_of_tales"]
EXTRA = ["me_astro_chaucer_astrolabe", "middleenglish_lanfrank_surgery", "middleenglish_mandeville_travels"]


def vec(ws):
    return np.mean([F.feats(w) for w in F.windows(ws)], axis=0)


def main():
    lib = {k: vec(ws) for k, ws in MD.library().items()}
    new = {k: vec(G.words(k + ".txt")) for k in MED + NON + EXTRA}
    va, vb = F.voynich()
    VA, VB = vec(va), vec(vb)
    M = np.array(list(lib.values()) + list(new.values()) + [VA, VB])
    sd = M.std(axis=0)
    sd[sd == 0] = 1
    dist = {k: (np.linalg.norm((v - VA) / sd) + np.linalg.norm((v - VB) / sd)) / 2 for k, v in new.items()}
    eight = MED + NON
    obs = np.mean([dist[k] for k in NON]) - np.mean([dist[k] for k in MED])
    stats = []
    for g in itertools.combinations(eight, 4):
        rest = [k for k in eight if k not in g]
        stats.append(np.mean([dist[k] for k in rest]) - np.mean([dist[k] for k in g]))
    p = np.mean(np.array(stats) >= obs - 1e-12)
    ok = max(dist[k] for k in MED) < min(dist[k] for k in NON)
    out = ["# Does medical writing sit closer to the Voynich?", "", "Pre-registration: `analyses/medical_group_prereg.md`.",
           "", "| Text | Group | Distance to Voynich (mean of halves) |", "|---|---|---|"]
    grp = {**{k: "medical" for k in MED}, **{k: "non-medical" for k in NON}, **{k: "reported only" for k in EXTRA}}
    out += [f"| {k} | {grp[k]} | {dist[k]:.2f} |" for k in sorted(new, key=dist.get)]
    out += ["", f"- Non-medical minus medical mean distance: {obs:+.2f}; exact p = {p:.3f}",
            f"- Every medical text nearer than every non-medical text: {'YES' if ok else 'NO'}",
            f"- Decision: **{'SUPPORTED' if ok else 'NOT SUPPORTED'}**"]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "medical_group_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
