"""Doa-Pleiades test, as pre-registered in analyses/doa_pleiades_prereg.md
(commit b1109f6). Usage: python3 doa_pleiades_test.py PATH_TO_ZL3b"""
import re, sys, random, collections
ZL = sys.argv[1]
DOA = ["f3v", "f13r", "f16r"]
sect, text, page = {}, collections.defaultdict(list), None
for raw in open(ZL, encoding="latin-1"):
    m = re.match(r"<(f\d+[rv]\d*)>\s*<!(.*)>", raw)
    if m:
        page = m.group(1); s = re.search(r"\$I=(\w)", m.group(2))
        sect[page] = s.group(1) if s else "?"; continue
    m = re.match(r"<(f\d+[rv]\d*)\.\d+[^,>]*,[^;>]*>\s*(.*)", raw)
    if m: text[m.group(1)].append(m.group(2))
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
W = {p: [w for t in ts for w in words(t)] for p, ts in text.items()}
types = {w for ws in W.values() for w in ws}
def chunks(w):
    s = ("^",) + w + ("$",)
    return {s[i:i+3] for i in range(len(s) - 2)}
cnt = collections.Counter(c for w in types for c in chunks(w))
rare = {c for c, n in cnt.items() if n < 20} - {("d", "o", "a")}
RC = {p: set().union(*[chunks(w) & rare for w in ws]) if ws else set()
      for p, ws in W.items()}
tgt = RC["f68r3"]
herb = [p for p in W if sect.get(p) == "H" and p not in DOA and W[p]]
L = sum(len(W[p]) for p in DOA)
def s1(tr): return len(set().union(*[RC[p] for p in tr]) & tgt)
def s2(tr): return len(RC[tr[0]] & RC[tr[1]] & RC[tr[2]])
o1, o2 = s1(DOA), s2(DOA)
rnd = random.Random(20261214); d1 = []; d2 = []
while len(d1) < 10000:
    tr = rnd.sample(herb, 3)
    if abs(sum(len(W[p]) for p in tr) - L) <= 0.25 * L:
        d1.append(s1(tr)); d2.append(s2(tr))
p1 = sum(x >= o1 for x in d1) / 1e4; p2 = sum(x >= o2 for x in d2) / 1e4
print(f"doa pages words: {L}; herbal pool: {len(herb)} pages")
print(f"PRIMARY S = {o1}, expected {sum(d1)/1e4:.2f}, p = {p1:.4f}",
      "SUPPORTED" if p1 < 0.05 else "NOT SUPPORTED")
print("  shared with f68r3:", sorted("".join(c) for c in set().union(*[RC[p] for p in DOA]) & tgt))
print(f"SECONDARY S2 = {o2}, expected {sum(d2)/1e4:.2f}, p = {p2:.4f}")
print("  shared by all three:", sorted("".join(c) for c in RC[DOA[0]] & RC[DOA[1]] & RC[DOA[2]]))
