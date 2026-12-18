#!/usr/bin/env python3
"""Are the bath repeats only from lumped entries? (analyses/bath_list_lines_prereg.md)

    python analyses/bath_list_lines_test.py
"""
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402

SEED, N = 20261218, 10_000


def read():
    sec, entries, cur = {}, [], []
    for line in open(ROOT / "Data" / "Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            sec[h.group(1)] = dict(re.findall(r"\$(\w)=(\w+)", h.group(2))).get("I")
            if cur:
                entries.append(cur)
                cur = []
            continue
        m = re.match(r"<(f[^.>]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if m and m.group(3).startswith("P") and sec.get(m.group(1)) == "B":
            ws = words_of(m.group(4))
            if len(ws) >= 4:
                cur.append(ws)
            if "<$>" in m.group(4) and cur:
                entries.append(cur)
                cur = []
    if cur:
        entries.append(cur)
    return entries


def R(lines):
    return sum(len(l) - len(set(l)) for l in lines)


def shuffle_in(groups, rng):
    out = []
    for g in groups:
        toks = np.array([w for l in g for w in l], dtype=object)[rng.permutation(sum(len(l) for l in g))]
        cuts = np.cumsum([len(l) for l in g])[:-1]
        out += [list(x) for x in np.split(toks, cuts)]
    return out


def main():
    entries = read()
    lines = [l for e in entries for l in e]
    obs = R(lines)
    rng = np.random.default_rng(SEED)
    n1 = np.array([R(shuffle_in([lines], rng)) for _ in range(N)])
    n2 = np.array([R(shuffle_in(entries, rng)) for _ in range(N)])
    p1 = (np.sum(n1 >= obs) + 1) / (N + 1)
    p2 = (np.sum(n2 >= obs) + 1) / (N + 1)
    h = sorted([(p1, 0), (p2, 1)])
    holm, run = [0, 0], 0
    for k, (p, i) in enumerate(h):
        run = max(run, min(1, (2 - k) * p))
        holm[i] = run
    v = lambda q: "SUPPORTED" if q < 0.01 else "NOT SUPPORTED"
    out = ["# Are the bath repeats only from lumped entries?", "", "Pre-registration: `analyses/bath_list_lines_prereg.md`.",
           f"{len(lines)} bath lines in {len(entries)} entries.", "",
           "| Test | Within-line repeats | Shuffled mean | Ratio | p | p (Holm) | Result |", "|---|---|---|---|---|---|---|",
           f"| 1 vs whole bath section | {obs} | {n1.mean():.1f} | {obs / n1.mean():.2f} | {p1:.3g} | {holm[0]:.3g} | {v(holm[0])} |",
           f"| 2 vs own entry | {obs} | {n2.mean():.1f} | {obs / n2.mean():.2f} | {p2:.3g} | {holm[1]:.3g} | {v(holm[1])} |"]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "bath_list_lines_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
