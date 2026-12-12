# Pre-registration: do herbal pages share spellings with the zodiac page of "their" sign?

Erin Rae Toppe. Written 12 December 2026, **before** any of the data below is collected or the test
is run. Change only by dated amendments below the line at the end.

## Background

The plant–star test (2 October 2026; rerun 17 November) found that opening words of herbal pages share
unusual spellings with the star labels on f67r2 and f68r1–3 far more than chance (14 vs 4.5 expected,
p = 0.0001). Medieval astrological herbals assign a plant to each zodiac sign. A short Latin tract of
about 1400 in the Thessalus tradition (Erfurt, Universitätsbibliothek, cod. CA. 4° 356, f. 177v) gives:

| Sign | Plant | Counts as a match if a source names |
|---|---|---|
| Aries | salvia | *Salvia*, sage |
| Taurus | colubrina | *Bistorta* / *Persicaria bistorta* / *Polygonum bistorta*, bistort, adderwort, snakeweed |
| Gemini | peristereon | *Verbena*, vervain |
| Cancer | symphytum | *Symphytum*, comfrey |
| Leo | cyclamen | *Cyclamen*, sowbread |
| Virgo | calamintha | *Calamintha* / *Clinopodium* / *Nepeta*, calamint, catmint |
| Libra | heliotropium | *Heliotropium*, heliotrope, turnsole |
| Scorpio | artemisia | any *Artemisia* (mugwort, wormwood, absinthium) |
| Sagittarius | anagallis | *Anagallis*, pimpernel |
| Pisces | aristolochia | *Aristolochia*, birthwort |

Capricorn and Aquarius have no surviving zodiac page and are left out. Matching is by genus or the
common names in the table only. A question mark after a name still counts.

## Hypothesis

If the book links plants to signs as this tradition does, the opening word of a herbal page whose plant
belongs to sign X should share an unusual spelling with the labels on sign X's zodiac page more often
than with the labels on other signs' pages.

## Data

**Plant identifications (fixed sources, nothing added later):**
1. `# Plant ID:` comments in the ZL3b transliteration (`Data/Zl3b-n.txt`).
2. voynich.nu, "old identifications" page (Th. Petersen; Ethel Voynich, Grolier and Beinecke notebooks):
   https://www.voynich.nu/extra/herb_oldid.html
3. The "Sherwood ID" column of the GA Sherman spreadsheet:
   https://julianbunn.org/Voynich/GA_Sherman_Voynich_Spreadsheet.htm

A herbal page **qualifies for sign X** if any of these sources names a plant counted for X in the table.
A page can qualify for more than one sign. Identifications for f3v, f6v, f9r, f13v, f16r, f19v, f23r,
f27v, f37r, f52r and f90r2 were already looked at; they are included and scored by the same rule.

**Zodiac pages and signs** (from the ZL3b page notes): Pisces f70v2; Aries f70v1, f71r; Taurus f71v,
f72r1; Gemini f72r2; Cancer f72r3; Leo f72v3; Virgo f72v2; Libra f72v1; Scorpio f73r; Sagittarius f73v.

**Words:** the opening word of each herbal page and every label word (locus code Lz) on each zodiac
page, read exactly as in the plant–star test: rare symbols `@nnn;` kept as one letter each, comments
and uncertain-reading brackets removed (first reading kept), `,` `.` `<->` split words.

**Unusual chunk:** as in the plant–star test, a three-letter chunk (word start and end marked) found in
fewer than 20 different word types in the whole transcription.

## Statistic

For each qualifying (page, sign) pair: hit = 1 if the page's opening word shares at least one unusual
chunk with at least one label word on that sign's zodiac page(s). **T = number of hits.**

## Null and decision

For each qualifying pair, replace its sign with one of the other nine signs drawn at random (10,000
draws, seed 20261212) and count hits. p = share of draws with hits ≥ T.

- **Supported** if p < 0.05 and there are at least 5 qualifying pairs.
- **Not supported** if p ≥ 0.05 with at least 5 qualifying pairs.
- **Underpowered** if fewer than 5 qualifying pairs: results reported as description only, no verdict.

All qualifying pages, their sources, the matched words and the shared chunks are listed either way.

## Secondary (reported, no verdict)

1. The same test using every word of the page's first line instead of only the opening word.
2. The same test with the Thessalus planet plants scored against the star labels on f67r2 and f68r1–3
   is **not** run here, because those labels cannot yet be assigned to individual planets.

---
Amendments (dated, below this line only):

**2026-12-12, results** (script `analyses/plant_sign_test.py`, run on ZL3b at commit 2f45b70).

- 19 qualifying (page, sign) pairs on 17 herbal pages, so the test qualifies for a verdict.
- **Primary (opening word): T = 0 of 19, expected 0.11, p = 1.0. Not supported.**
- Secondary (whole first line): 1 of 19, expected 2.12, p = 0.91.
- Sensitivity was low: only 16 of 129 herbal opening words share any unusual chunk with any zodiac
  label, so even a real link would rarely show up this way. None of the 17 qualifying pages is
  among those 16.

Notes on how the rules were applied, decided before scoring:
- `# Plant ID:` notes that continue onto following comment lines were read together, stopping at
  `# Ref`, `# Same`, a blank `#` line, or a line describing the page layout.
- Sources 2 and 3 could not be downloaded from this environment; their entries were obtained by
  asking a web-reading tool for every row naming a listed plant, and are written into the script.
  A missed row is possible.
- f26r qualified for Scorpio from the note "Flower like artemisium absinth / wermuth but leaves are
  not", which arguably rejects Artemisia. Removing it does not change the result.
- f7v ("Polygonum persicarum") was not counted for Taurus: it names *Persicaria*, not bistort.
