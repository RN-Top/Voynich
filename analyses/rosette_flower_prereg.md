# Pre-registration: do the words on three round diagrams match plant names?

Erin Rae Toppe. Written 12 December 2026, **before** the test is run. Change only by dated
amendments below the line at the end.

## Idea (from the project author)

Three round diagrams look like flowers at their centre, seen from above:
- **f69r**: "organ pipes" radiating from a small circle with a star (ZL3b page note).
- **f69v**: speckled lobed ring with spokes; 28 words along radiating segments.
- **f70r2**: a face in the centre with 8 lozenges (petal-like rays).

If the centres are flowers, the words written on these diagrams should share unusual spellings
with plant names, taken here as the opening words of the herbal pages, more often than words
from other non-herbal pages do.

## Data (ZL3b, read exactly as in the plant–star test)

- **Diagram words (D):** every word on f69r, f69v and f70r2 (all loci: labels, rings, radial
  words and the paragraph).
- **Herbal opening words (H):** the first word of the first paragraph line of every page marked
  `$I=H` (129 pages).
- **Comparison pool:** every word on all other pages marked astronomical, cosmological or zodiac
  (`$I=A`, `$I=C`, `$I=Z`), excluding the three diagram pages.
- Rare symbols `@nnn;` count as one letter each; comments and uncertain-reading brackets removed
  (first reading kept); `,` `.` `<->` split words.

## Unusual chunk

A three-letter chunk (word start and end marked) found in fewer than 20 different word types in
the whole transcription.

## Statistic

S = number of herbal opening words that share at least one unusual chunk with at least one
diagram word.

## Null and decision

Draw the same number of words as D from the comparison pool at random (10,000 draws, seed
20261213) and count S for each draw. p = share of draws with S at least the observed value.

- **Supported** if p < 0.01 (same threshold as the plant–star test).
- **Not supported** otherwise.

The matching herbal pages, diagram words and shared chunks are listed either way.

---
Amendments (dated, below this line only):

**2026-12-12, results** (`analyses/rosette_flower_test.py`, ZL3b at commit 2f45b70).

- 546 diagram words; comparison pool 3,364 words; 128 herbal opening words (one `$I=H` page has
  no paragraph line, so 128, not 129).
- **S = 9, expected 18.74, p = 0.998. Not supported.** The diagram words share unusual
  spellings with herbal opening words *less* often than other astronomical and cosmological
  words do.
