# Pre-registration: zodiac anchors — does each sign's page have its own repeated words?

Committed 2026-12-16, **before** the test below is run. Amend only below the line at the end.

## Idea

Statistics of the whole text cannot tell what is inside it (`verbose_replication_prereg.md`). The other way in is
an anchor: a place where we know what is meant. Each zodiac page shows a known sign (and several carry a month
name in the Roman alphabet: Mars, Abril, May …). If the Voynich text names the sign or month, a word should recur
on that sign's page(s) and nowhere else in the book.

## Data (ZL3b, words read as in `plant_star_test.py`)

All words (ring text Cc and figure labels Lz) on the 12 zodiac pages, grouped into 10 signs:
Pisces f70v2; Aries f70v1 + f71r; Taurus f71v + f72r1; Gemini f72r2; Cancer f72r3; Leo f72v3; Virgo f72v2;
Libra f72v1; Scorpio f73r; Sagittarius f73v.

## Statistic

S = number of word types that occur at least twice within one sign and **nowhere else in the whole book**
(no other sign, no other section).

## Null

Shuffle all zodiac-section word tokens among the 10 signs, keeping each sign's word count (10,000 shuffles,
seed 20261216), and recount S. Pass: p < 0.01.

## Decision

**Supported** if it passes: the signs carry their own words, and those words are listed as candidate sign or
month names. **Not supported** otherwise. The words are listed either way, as description.

Caution stated in advance: the Voynich repeats words locally on many pages, so a pass shows page-specific
vocabulary, which fits sign names but does not prove them.

---
Amendments (dated, below this line only):

**2026-12-16, results** (`analyses/zodiac_anchor_test.py`; report `output/zodiac_anchor_report.md`).
1,314 zodiac words, 775 types. S = 1 vs 1.4 by chance, p = 0.77. **Not supported.** The single word is
*okeodaly*, twice on Taurus (f71v/f72r1) and nowhere else. No sign has a recurring word of its own, so no sign
or month name shows up as a repeated, page-specific word. (A name written once per page, like the Roman-alphabet
month names, would not be caught by this test.)
