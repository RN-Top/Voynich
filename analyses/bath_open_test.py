#!/usr/bin/env python3
"""Open search for repeated phrases on the bath pages (analyses/bath_open_prereg.md)

    python analyses/bath_open_test.py
"""
import re
import sys
from collections import Counter
from pathlib import Path

from scipy.stats import poisson

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
from plant_star_test import words_of, show  # noqa: E402


def lines_by_page(section):
    sec, order, lines = {}, [], {}
    for line in open(ROOT / "Data" / "Zl3b-n.txt", encoding="utf-8", errors="ignore"):
        h = re.match(r"<(f[^.>]+)>\s+<!(.*)>", line)
        if h:
            sec[h.group(1)] = dict(re.findall(r"\$(\w)=(\w+)", h.group(2))).get("I")
            continue
        m = re.match(r"<(f[^.>]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if m and m.group(3).startswith("P") and sec.get(m.group(1)) == section:
            f = m.group(1)
            if f not in lines:
                order.append(f)
                lines[f] = []
            lines[f].append(words_of(m.group(4)))
    return order, lines


def counts(pages, lines):
    pc, a, b = Counter(), Counter(), Counter()
    for f in pages:
        for ws in lines[f]:
            for x, y in zip(ws, ws[1:]):
                pc[(x, y)] += 1
                a[x] += 1
                b[y] += 1
    return pc, a, b, sum(pc.values())


def run(section):
    order, lines = lines_by_page(section)
    disc, conf = order[0::2], order[1::2]
    pc, a, b, n = counts(disc, lines)
    cand = [(pc[k] / (a[k[0]] * b[k[1]] / n), k) for k in pc if pc[k] >= 3]
    top = [k for _, k in sorted(cand, reverse=True)[:20]]
    qc, qa, qb, qn = counts(conf, lines)
    res = []
    for k in top:
        exp = qa[k[0]] * qb[k[1]] / qn if qn else 0
        obs = qc[k]
        p = poisson.sf(obs - 1, exp) if exp > 0 else (0.0 if obs > 0 else 1.0)
        res.append([k, pc[k], obs, exp, p])
    o = sorted(range(len(res)), key=lambda i: res[i][4])
    run_ = 0
    for r, i in enumerate(o):
        run_ = max(run_, min(1, (len(res) - r) * res[i][4]))
        res[i].append(run_)
    return len(order), res


def main():
    out = ["# Open search for repeated phrases on the bath pages", "",
           "Pre-registration: `analyses/bath_open_prereg.md`."]
    for sec, name in [("B", "Bath"), ("H", "Herbal (for scale)")]:
        npg, res = run(sec)
        ok = [r for r in res if r[5] < 0.01]
        out += ["", f"## {name}: {npg} pages, {len(ok)} of 20 phrases confirmed", "",
                "| Phrase | Discovery count | Confirmation count | Expected | p | p (Holm) |", "|---|---|---|---|---|---|"]
        out += [f"| {show(k[0])} {show(k[1])} | {d} | {o} | {e:.2f} | {p:.2g} | {h:.2g} |" for k, d, o, e, p, h in res]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "bath_open_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
