#!/usr/bin/env python3
"""Medical vs non-medical Greek (analyses/medical_greek_prereg.md)

    python analyses/medical_greek_test.py
"""
import itertools
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import fingerprint_test as F  # noqa: E402
import fingerprint2_test as G  # noqa: E402
import medical_group_test as MG  # noqa: E402
import merge_doubles_test as MD  # noqa: E402

MED = ["grc_med_galen", "grc_med_hippocrates", "grc_med_hippocrates_b", "grc_med_aretaeus"]
NON = ["grc_non_thucydides", "grc_non_xenophon", "grc_non_plato", "grc_non_plutarch"]


def main():
    vec = MG.vec
    lib = {k: vec(ws) for k, ws in MD.library().items()}
    keys = MED + NON + MG.MED + MG.NON
    new = {k: vec(G.words(k + ".txt")) for k in keys}
    va, vb = F.voynich()
    VA, VB = vec(va), vec(vb)
    M = np.array(list(lib.values()) + list(new.values()) + [VA, VB])
    sd = M.std(axis=0)
    sd[sd == 0] = 1
    dist = {k: (np.linalg.norm((v - VA) / sd) + np.linalg.norm((v - VB) / sd)) / 2 for k, v in new.items()}

    def diff(med, non):
        return np.mean([dist[k] for k in non]) - np.mean([dist[k] for k in med])

    def splits(eight):
        return [diff(g, [k for k in eight if k not in g]) for g in itertools.combinations(eight, 4)]
    obs = diff(MED, NON)
    s = np.array(splits(MED + NON))
    p = np.mean(s >= obs - 1e-12)
    ok = max(dist[k] for k in MED) < min(dist[k] for k in NON)
    oe = diff(MG.MED, MG.NON)
    se = np.array(splits(MG.MED + MG.NON))
    pooled = np.mean([(a + b) >= obs + oe - 1e-12 for a in s for b in se])
    out = ["# Medical vs non-medical writing in Greek", "", "Pre-registration: `analyses/medical_greek_prereg.md`.", "",
           "| Text | Group | Distance to Voynich |", "|---|---|---|"]
    grp = lambda k: "medical" if "_med_" in k else "non-medical"
    out += [f"| {k} | {grp(k)} | {dist[k]:.2f} |" for k in sorted(MED + NON, key=dist.get)]
    out += ["", f"- Greek: non-medical minus medical {obs:+.2f}; exact p = {p:.3f}; every medical nearer: "
            f"{'YES' if ok else 'NO'} → **{'SUPPORTED' if ok else 'NOT SUPPORTED'}**",
            f"- Pooled with Middle English (descriptive): English {oe:+.2f}, Greek {obs:+.2f}; p = {pooled:.3f}"]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "medical_greek_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
