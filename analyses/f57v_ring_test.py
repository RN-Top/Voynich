#!/usr/bin/env python3
"""Are the f57v ring signs used elsewhere? (analyses/f57v_ring_prereg.md)

    python analyses/f57v_ring_test.py
"""
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "Data" / "Zl3b-n.txt"


def signs(text):
    text = re.sub(r"<![^>]*>", "", text)
    text = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", text)
    text = re.sub(r"<[^>]*>|[{}'*?.,\s%-]", "", text)
    return re.findall(r"@\d+;|.", text)


def main():
    ring, total, para, folios = [], Counter(), Counter(), defaultdict(set)
    for line in open(CORPUS, encoding="utf-8", errors="ignore"):
        m = re.match(r"<(f[^.>]+)\.(\d+),.(\w+)>\s+(.*)", line)
        if not m:
            continue
        folio, num, code, s = m.group(1), m.group(2), m.group(3), signs(m.group(4))
        if folio == "f57v":
            if num == "3":
                ring = s
            continue
        for g in s:
            total[g] += 1
            folios[g].add(folio)
            if code.startswith("P"):
                para[g] += 1
    uniq = list(dict.fromkeys(ring))
    L = ["# Are the f57v ring signs used elsewhere?", "",
         f"Pre-registration: `analyses/f57v_ring_prereg.md`. Ring length {len(ring)} signs, "
         f"{len(uniq)} distinct.", "", "| Sign | In ring | Rest of book | In paragraph text | Folios |",
         "|---|---|---|---|---|"]
    rc = Counter(ring)
    for g in uniq:
        L.append(f"| {g} | {rc[g]} | {total[g]} | {para[g]} | {len(folios[g])} |")
    missing = [g for g in uniq if not (folios[g] - {"f66r"})]
    nopara = [g for g in uniq if para[g] == 0]
    if not nopara:
        verdict = "SHARED SIGNS (fits a key)"
    elif len(missing) * 2 >= len(uniq):
        verdict = "OWN SIGN SET (does not fit a key)"
    else:
        verdict = "MIXED"
    L += ["", f"- Signs found nowhere else (f66r cross-refs aside): {', '.join(missing) or 'none'}",
          f"- Signs never in paragraph text elsewhere: {', '.join(nopara) or 'none'}",
          f"- Decision: **{verdict}**"]
    out = "\n".join(L) + "\n"
    (ROOT / "output" / "f57v_ring_report.md").write_text(out, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
