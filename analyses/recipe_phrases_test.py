#!/usr/bin/env python3
"""Do the recipe pages repeat phrases like real recipes? (analyses/recipe_phrases_prereg.md)

    python analyses/recipe_phrases_test.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analyses"))
import bath_open_test as B  # noqa: E402
import fingerprint_test as F  # noqa: E402
from plant_star_test import show  # noqa: E402


def score(order, lines):
    disc, conf = order[0::2], order[1::2]
    pc, a, b, n = B.counts(disc, lines)
    cand = [(pc[k] / (a[k[0]] * b[k[1]] / n), k) for k in pc if pc[k] >= 3]
    top = [k for _, k in sorted(cand, reverse=True)[:20]]
    qc, qa, qb, qn = B.counts(conf, lines)
    res = []
    for k in top:
        exp = qa[k[0]] * qb[k[1]] / qn
        obs = qc[k]
        p = B.poisson.sf(obs - 1, exp) if exp > 0 else (0.0 if obs > 0 else 1.0)
        res.append([k, pc[k], obs, exp, p])
    o = sorted(range(len(res)), key=lambda i: res[i][4])
    run = 0
    for r, i in enumerate(o):
        run = max(run, min(1, (len(res) - r) * res[i][4]))
        res[i].append(run)
    return res


def text_pages(fname):
    ws = ["".join(w) for w in F.base(fname)][:15000]
    lines = [ws[i:i + 9] for i in range(0, len(ws), 9)]
    pages = {f"p{j}": lines[j * 30:(j + 1) * 30] for j in range((len(lines) + 29) // 30)}
    return list(pages), pages


def main():
    sets = [("Voynich recipe pages (section S)", *B.lines_by_page("S"))]
    for f, nm in [("latin_apicius_recipes.txt", "Apicius (real recipes)"),
                  ("latin_celsus_pharmacy_5_6.txt", "Celsus 5–6 (real pharmacy)")]:
        sets.append((nm, *text_pages(f)))
    out = ["# Do the recipe pages repeat phrases like real recipes?", "",
           "Pre-registration: `analyses/recipe_phrases_prereg.md`."]
    for nm, order, lines in sets:
        res = score(order, lines)
        ok = [r for r in res if r[5] < 0.01]
        out += ["", f"## {nm}: {len(order)} pages, **{len(ok)} of 20 phrases confirmed**", "",
                "| Phrase | Discovery | Confirmation | Expected | p (Holm) |", "|---|---|---|---|---|"]
        out += [f"| {show(k[0])} {show(k[1])} | {d} | {o} | {e:.2f} | {h:.2g} |" for k, d, o, e, p, h in res]
    rep = "\n".join(out) + "\n"
    (ROOT / "output" / "recipe_phrases_report.md").write_text(rep, encoding="utf-8")
    print(rep)


if __name__ == "__main__":
    main()
