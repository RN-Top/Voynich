#!/usr/bin/env python3
"""Are the bath entries ingredient lists? (analyses/bath_list_prereg.md)

    python analyses/bath_list_test.py
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import bath_guide_test as BG  # noqa: E402
import fingerprint_test as F  # noqa: E402

SEED, N = 20261218, 10_000


def R(entries):
    return sum(len(e) - len(set(e)) for e in entries)


def shuffled(entries, rng, n):
    toks = np.array([w for e in entries for w in e], dtype=object)
    cuts = np.cumsum([len(e) for e in entries])[:-1]
    out = []
    for _ in range(n):
        perm = toks[rng.permutation(len(toks))]
        out.append(R([list(x) for x in np.split(perm, cuts)]))
    return np.array(out)


def main():
    ent, _ = BG.read()
    rng = np.random.default_rng(SEED)
    bath = ent["B"]
    obs = R(bath)
    null = shuffled(bath, rng, N)
    p_low = (np.sum(null <= obs) + 1) / (N + 1)
    p_high = (np.sum(null >= obs) + 1) / (N + 1)
    med = int(np.median([len(e) for e in bath]))
    api = ["".join(w) for w in F.base("latin_apicius_recipes.txt")][:15000]
    api_e = [api[i:i + med] for i in range(0, len(api) - med + 1, med)]
    desc = []
    for nm, es in [("Herbal", ent["H"]), ("Recipe pages (S)", ent["S"]), (f"Apicius, entries of {med} words", api_e)]:
        nl = shuffled(es, rng, 300)
        desc.append((nm, R(es), nl.mean()))
    verdict = "LIST-LIKE (supported)" if p_low < 0.01 else (
        "MORE REPEATS THAN CHANCE (not list-like)" if p_high < 0.01 else "NOT SUPPORTED (no difference)")
    out = ["# Are the bath entries ingredient lists?", "", "Pre-registration: `analyses/bath_list_prereg.md`.", "",
           f"- Bath: {len(bath)} entries (median {med} words). Within-entry repeats **{obs}** vs {null.mean():.1f} "
           f"shuffled (ratio {obs / null.mean():.2f}).",
           f"- p (fewer than chance) = {p_low:.3g}; p (more than chance) = {p_high:.3g} → **{verdict}**", "",
           "| Text | Within-entry repeats | Shuffled mean | Ratio |", "|---|---|---|---|",
           f"| Bath | {obs} | {null.mean():.1f} | {obs / null.mean():.2f} |"]
    out += [f"| {nm} | {o} | {m:.1f} | {o / m:.2f} |" for nm, o, m in desc]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "bath_list_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
