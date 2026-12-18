#!/usr/bin/env python3
"""Are the bath pages written like a bath guide? (analyses/bath_guide_prereg.md)

    python analyses/bath_guide_test.py
"""
import itertools
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of, chunks, show, RARE_TYPES  # noqa: E402

SEED, N = 20261218, 10_000


def read():
    sec, types, ent, cur, page = {}, set(), defaultdict(list), [], None
    for line in open(ROOT / "Data" / "Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            sec[h.group(1)] = dict(re.findall(r"\$(\w)=(\w+)", h.group(2))).get("I")
            continue
        m = re.match(r"<(f[^.>]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if not m:
            continue
        ws = words_of(m.group(4))
        types.update(ws)
        if not m.group(3).startswith("P"):
            continue
        f, s = m.group(1), sec.get(m.group(1))
        if f != page:
            if cur and page:
                ent[sec.get(page)].append(cur)
            cur, page = [], f
        cur += ws
        if "<$>" in m.group(4):
            ent[s].append(cur)
            cur = []
    if cur:
        ent[sec.get(page)].append(cur)
    return {k: [e for e in v if len(e) >= 5] for k, v in ent.items()}, types


def main():
    ent, types = read()
    freq = defaultdict(int)
    for w in types:
        for c in chunks(w):
            freq[c] += 1
    rare = lambda w: {c for c in chunks(w) if freq[c] < RARE_TYPES}

    def alike(words):
        R = [rare(w) for w in words]
        pairs = list(itertools.combinations(range(len(words)), 2))
        return np.mean([words[i] == words[j] or bool(R[i] & R[j]) for i, j in pairs])
    rng = np.random.default_rng(SEED)

    def test(es, n):
        obs = alike([e[0] for e in es])
        null = np.array([alike([e[rng.integers(1, len(e))] for e in es]) for _ in range(n)])
        return obs, null.mean(), (np.sum(null >= obs) + 1) / (n + 1)
    bath = ent["B"]
    o, m, p = test(bath, N)
    oh, mh, ph = test(ent["H"], 1000)
    cover = Counter(w for e in bath for w in set(e))
    top = cover.most_common(12)
    firsts = Counter(e[0] for e in bath).most_common(8)
    out = ["# Are the bath pages written like a bath guide?", "", "Pre-registration: `analyses/bath_guide_prereg.md`. "
           f"{len(bath)} bath entries.", "",
           f"- First words alike (identical or sharing a rare chunk): **{o:.4f}** of entry pairs vs {m:.4f} for random "
           f"later words; p = {p:.3g} → **{'SUPPORTED' if p < 0.01 else 'NOT SUPPORTED'}**",
           f"- For scale, herbal section ({len(ent['H'])} entries): {oh:.4f} vs {mh:.4f} (p = {ph:.3g}, 1,000 draws)", "",
           "Most common first words of bath entries: " + ", ".join(f"{show(w)} ({c})" for w, c in firsts), "",
           "Words found in the most bath entries (share of entries): " +
           ", ".join(f"{show(w)} ({c / len(bath):.0%})" for w, c in top)]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "bath_guide_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
