#!/usr/bin/env python3
"""Do -dy words sit in fixed places? (analyses/dy_position_prereg.md)

    python analyses/dy_position_test.py
"""
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of  # noqa: E402

SEED, N = 20261218, 1000
CORPUS = ROOT / "Data" / "Zl3b-n.txt"


def read():
    lines, entries, sec, cur, curpage = [], [], {}, [], None
    for line in open(CORPUS, encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            sec[h.group(1)] = dict(re.findall(r"\$(\w)=(\w+)", h.group(2))).get("I")
            continue
        m = re.match(r"<(f[^.>]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if not m or not m.group(3).startswith("P"):
            continue
        f, body = m.group(1), m.group(4)
        ws = words_of(body)
        if len(ws) >= 4:
            lines.append(ws)
        if sec.get(f) == "S":
            if f != curpage:
                if cur:
                    entries.append(cur)
                cur, curpage = [], f
            cur += ws
            if "<$>" in body:
                entries.append(cur)
                cur = []
    if cur:
        entries.append(cur)
    return lines, [e for e in entries if len(e) >= 4]


def main():
    lines, entries = read()
    rng = np.random.default_rng(SEED)

    def pos_counts(ls):
        c = np.zeros(4)
        for ws in ls:
            for i, w in enumerate(ws):
                if w.endswith("dy"):
                    c[0 if i == 0 else 1 if i == 1 else 3 if i == len(ws) - 1 else 2] += 1
        return c
    obs1 = pos_counts(lines)
    sh = np.array([pos_counts([list(rng.permutation(ws)) for ws in lines]) for _ in range(N)])
    exp1 = sh.mean(0)
    chi = lambda c: np.sum((c - exp1) ** 2 / exp1)
    c_obs = chi(obs1)
    c_null = np.array([chi(s) for s in sh])
    p1 = (np.sum(c_null >= c_obs) + 1) / (N + 1)

    def front(es):
        a = [w.endswith("dy") for e in es for w in e[:3]]
        b = [w.endswith("dy") for e in es for w in e[3:]]
        return np.mean(a) - np.mean(b)
    t2 = front(entries)
    n2 = np.array([front([list(rng.permutation(e)) for e in entries]) for _ in range(N)])
    p2 = (np.sum(np.abs(n2 - n2.mean()) >= abs(t2 - n2.mean())) + 1) / (N + 1)
    h = sorted([(p1, 0), (p2, 1)])
    holm, run = [0, 0], 0
    for k, (p, i) in enumerate(h):
        run = max(run, min(1, (2 - k) * p))
        holm[i] = run
    v = lambda q: "SUPPORTED" if q < 0.01 else "NOT SUPPORTED"
    names = ["first word", "second word", "middle", "last word"]
    out = ["# Do -dy words sit in fixed places?", "", "Pre-registration: `analyses/dy_position_prereg.md`. "
           f"{len(lines)} lines (4+ words); {len(entries)} recipe entries.", "",
           "| Place in line | -dy words | Expected after shuffling | Ratio |", "|---|---|---|---|"]
    out += [f"| {n} | {int(o)} | {e:.0f} | {o / e:.2f} |" for n, o, e in zip(names, obs1, exp1)]
    e1 = np.mean([w.endswith("dy") for e in entries for w in e[:3]])
    e2 = np.mean([w.endswith("dy") for e in entries for w in e[3:]])
    out += ["", f"Recipe entries: -dy share in the first 3 words {e1:.3f}, in the rest {e2:.3f}.", "",
            "| Test | Statistic | p | p (Holm) | Result |", "|---|---|---|---|---|",
            f"| 1 Line position | chi-square {c_obs:.1f} (shuffled mean {c_null.mean():.1f}) | {p1:.3g} | {holm[0]:.3g} | {v(holm[0])} |",
            f"| 2 Entry start vs rest | {t2:+.3f} (shuffled mean {n2.mean():+.3f}) | {p2:.3g} | {holm[1]:.3g} | {v(holm[1])} |"]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "dy_position_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
