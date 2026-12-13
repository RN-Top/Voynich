"""Rosette-flower test, run as pre-registered in
analyses/rosette_flower_prereg.md (commit 379e38d).
Usage: python3 rosette_flower_test.py PATH_TO_ZL3b"""
import re, sys, random, collections
ZL = sys.argv[1]
DIAG = {"f69r", "f69v", "f70r2"}
sect, text, page = {}, collections.defaultdict(list), None
for raw in open(ZL, encoding="latin-1"):
    m = re.match(r"<(f\d+[rv]\d*)>\s*<!(.*)>", raw)
    if m:
        page = m.group(1)
        s = re.search(r"\$I=(\w)", m.group(2))
        sect[page] = s.group(1) if s else "?"
        continue
    m = re.match(r"<(f\d+[rv]\d*)\.\d+[^,>]*,([^;>]*)>\s*(.*)", raw)
    if m: text[m.group(1)].append((m.group(2), m.group(3)))

def words(t):
    t = re.sub(r"<![^>]*>", "", t)
    t = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", t)
    t = re.sub(r"\{[^}]*\}", "", t)
    t = re.sub(r"<->", ".", t); t = re.sub(r"<[^>]*>", "", t)
    out = []
    for w in re.split(r"[.,\s]+", t):
        w = re.sub(r"[^a-z@0-9;]", "", w)
        if w: out.append(tuple(re.findall(r"@\d+;|[a-z]", w)))
    return out

types = {w for p in text for c, t in text[p] for w in words(t)}
def chunks(w):
    s = ("^",) + w + ("$",)
    return {s[i:i+3] for i in range(len(s) - 2)}
cnt = collections.Counter(c for w in types for c in chunks(w))
rare = {c for c, n in cnt.items() if n < 20}
def rc(w): return chunks(w) & rare

H = {}
for p in text:
    if sect.get(p) == "H":
        for code, t in text[p]:
            if code.strip().lstrip("@+*=&~").startswith("P"):
                ws = words(t)
                if ws: H[p] = ws[0]
                break
D = [w for p in DIAG for c, t in text[p] for w in words(t)]
POOL = [w for p in text if sect.get(p) in ("A", "C", "Z") and p not in DIAG
        for c, t in text[p] for w in words(t)]
Hrc = {p: rc(w) for p, w in H.items()}
def S(ws):
    ch = set().union(*[rc(w) for w in ws])
    return sum(1 for p in H if Hrc[p] & ch)
obs = S(D)
rnd = random.Random(20261213)
draws = [S(rnd.sample(POOL, len(D))) for _ in range(10000)]
p = sum(d >= obs for d in draws) / 10000
print(f"herbal opening words: {len(H)}; diagram words: {len(D)}; pool: {len(POOL)}")
print(f"S = {obs}, expected {sum(draws)/len(draws):.2f}, p = {p:.4f}")
print("SUPPORTED" if p < 0.01 else "NOT SUPPORTED")
dch = {}
for w in D:
    for c in rc(w): dch.setdefault(c, set()).add("".join(w))
for pg in sorted(H, key=lambda x: (int(re.findall(r"\d+", x)[0]), x)):
    sh = Hrc[pg] & set(dch)
    if sh:
        print(f"  {pg} {''.join(H[pg])}: " + "; ".join(
            f"{''.join(c)} in {', '.join(sorted(dch[c])[:3])}" for c in sh))
