"""Plant-sign test, run as pre-registered in analyses/plant_sign_prereg.md
(commit c722e03). Usage: python3 plant_sign_test.py PATH_TO_ZL3b"""
import re, sys, random, collections
ZL = sys.argv[1]
SIGN_PAGES = {"Pisces": ["f70v2"], "Aries": ["f70v1", "f71r"],
              "Taurus": ["f71v", "f72r1"], "Gemini": ["f72r2"],
              "Cancer": ["f72r3"], "Leo": ["f72v3"], "Virgo": ["f72v2"],
              "Libra": ["f72v1"], "Scorpio": ["f73r"],
              "Sagittarius": ["f73v"]}
PATTERNS = {
 "Aries": r"salvi|salva\b|\bsage\b|salbei",
 "Taurus": r"bistort|persicaria bistorta|polygonum bistorta|adderwort|snakeweed|natterwurz",
 "Gemini": r"verben|vervain|eisenkraut",
 "Cancer": r"symphyt|comfrey|beinwell",
 "Leo": r"cyclamen|sowbread|alpenveilchen",
 "Virgo": r"calamint|clinopod|nepeta|catmint|katzenminze",
 "Libra": r"heliotrop|turnsole",
 "Scorpio": r"artemisi|mugwort|wormwood|absinth|wermut|beifu",
 "Sagittarius": r"anagallis|pimpernel|gauchheil",
 "Pisces": r"aristoloch|asistoloch|birthwort|osterluzei",
}
# sources 2 and 3, transcribed from the hits returned (see run notes)
EXTERNAL = [
 ("f21v", "Petersen", "Salvia?, Steinbrech"),
 ("f43v", "Petersen", "polygonum?, Bistorta?"),
 ("f7v", "Petersen", "Polygonum persicarum (ELV), Bisangia?"),
 ("f8v", "ELV Grolier", "Oleander? Verbena?"),
 ("f21r", "Petersen", "Polygonum, Eisenkraut, Tymium"),
 ("f26v", "Petersen", "verbena foenica, Creutzwurz"),
 ("f51v", "ELV Grolier", "Lycopsis, Symphytum"),
 ("f49v", "Petersen", "Holm: cyclamen. Alpenveilchen."),
 ("f90r2", "Petersen", "Wermuth, Absinthium, Artemisium"),
 ("f95v1", "Petersen", "Wermut, Artemisium, Absinthium"),
 ("f6r", "ELV Grolier", "Aristolochia?"),
 ("f52r", "ELV Grolier", "Aristolochia?"),
 ("f56v", "ELV Grolier", "Aristolochia?"),
 ("f66v", "ELV Grolier", "Asistolochia?"),
 ("f8v", "Sherwood", "Symphytum officinale / Comfrey"),
 ("f21r", "Sherwood", "Anagallis arvensis / Pimpernel"),
 ("f22r", "Sherwood", "Verbena officinalis / Common Vervain"),
 ("f28r", "Sherwood", "Aristolochia / Birthwort"),
 ("f51v", "Sherwood", "Salva officinalis / Sage"),
]
STOP = re.compile(r"^#\s*$|^# (Ref|Same|Transcription|In the left|Has extr)|paragraph|label|\blines?\b|\bcut\b", re.I)

pages, herbal, ids, text = {}, set(), [], collections.defaultdict(list)
page = None; inid = False
for raw in open(ZL, encoding="latin-1"):
    line = raw.rstrip("\n")
    m = re.match(r"<(f\d+[rv]\d*)>\s*<!(.*)>", line)
    if m:
        page = m.group(1); inid = False
        if "$I=H" in m.group(2): herbal.add(page)
        continue
    if line.startswith("# Plant ID"):
        ids.append((page, "ZL3b note", line[len("# Plant ID:"):].strip())); inid = True; continue
    if line.startswith("#"):
        if inid and not STOP.search(line):
            ids.append((page, "ZL3b note", line[1:].strip()))
        else: inid = False
        continue
    inid = False
    m = re.match(r"<(f\d+[rv]\d*)\.(\d+)[^,>]*,([^;>]*)>\s*(.*)", line)
    if m: text[m.group(1)].append((m.group(3), m.group(4)))

def words(t):
    t = re.sub(r"<![^>]*>", "", t)
    t = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", t)
    t = re.sub(r"\{[^}]*\}", "", t)
    t = re.sub(r"<->", ".", t); t = re.sub(r"<[^>]*>", "", t)
    out = []
    for w in re.split(r"[.,\s]+", t):
        w = re.sub(r"[^a-z@0-9;]", "", w)
        if w: out.append(re.findall(r"@\d+;|[a-z]", w))
    return out

alltypes = set()
for p, ls in text.items():
    for code, t in ls:
        for w in words(t): alltypes.add(tuple(w))
def chunks(w):
    s = ["^"] + list(w) + ["$"]
    return {tuple(s[i:i+3]) for i in range(len(s) - 2)}
cnt = collections.Counter(c for w in alltypes for c in chunks(w))
rare = {c for c, n in cnt.items() if n < 20}
def rchunks(w): return chunks(w) & rare

def opening(p):
    for code, t in text.get(p, []):
        if code.strip().lstrip("@+*=&~").startswith("P"):
            ws = words(t); return ws[0] if ws else None
def firstline(p):
    for code, t in text.get(p, []):
        if code.strip().lstrip("@+*=&~").startswith("P"): return words(t)
SIGNCH = {s: set().union(*[rchunks(w) for pg in pp for code, t in text[pg]
          if code.strip().lstrip("@+*=&~").startswith("Lz") for w in words(t)])
          for s, pp in SIGN_PAGES.items()}

qual = collections.defaultdict(set); why = collections.defaultdict(list)
for p, src, s in ids + EXTERNAL:
    for sign, pat in PATTERNS.items():
        if re.search(pat, s, re.I):
            qual[p].add(sign); why[(p, sign)].append(f"{src}: {s}")
pairs = sorted((p, s) for p in qual if p in herbal for s in qual[p])
dropped = sorted(p for p in qual if p not in herbal)
def hit(ws, sign): return any(rchunks(w) & SIGNCH[sign] for w in ws)
def run(getw, label):
    T = 0; rows = []
    for p, s in pairs:
        ws = getw(p); ws = [ws] if ws and isinstance(ws[0], str) else (ws or [])
        h = hit(ws, s); T += h
        shared = sorted({"".join(c) for w in ws for c in rchunks(w) & SIGNCH[s]})
        rows.append((p, s, " ".join("".join(w) for w in ws[:1]), h, shared))
    rnd = random.Random(20261212); ge = 0; tot = 0
    for _ in range(10000):
        n = 0
        for p, s in pairs:
            ws = getw(p); ws = [ws] if ws and isinstance(ws[0], str) else (ws or [])
            n += hit(ws, rnd.choice([x for x in SIGN_PAGES if x != s]))
        tot += n; ge += n >= T
    return T, tot / 10000, (ge + 1) / 10001, rows
print("herbal pages:", len(herbal), " qualifying pairs:", len(pairs))
print("qualifying but not herbal (excluded):", dropped)
for p, s in pairs: print(" ", p, s, "|", " || ".join(why[(p, s)]))
T, E, pv, rows = run(opening, "opening")
print(f"\nPRIMARY (opening word): T = {T} of {len(pairs)}, expected {E:.2f}, p = {pv:.4f}")
for r in rows: print("  ", r)
T2, E2, pv2, _ = run(firstline, "firstline")
print(f"SECONDARY (first line): T = {T2} of {len(pairs)}, expected {E2:.2f}, p = {pv2:.4f}")
