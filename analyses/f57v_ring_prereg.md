# Pre-registration: are the signs in the f57v ring used anywhere else in the book?

Committed 2026-12-16, **before** the counts below are made. Amend only below the line at the end.

## Idea

The round diagram on f57v has a ring (ZL3b locus `f57v.3`) in which one run of about 17 separate signs is
written four times. Lisa Fagin Davis notes that f57v is in a different hand (Scribe 1) from the other three
pages of its bifolium (Scribe 5), and that much of its text is in very rare characters. One idea is that the
ring is a key: a list of the book's signs. A key lists signs the book actually uses, so its signs should turn
up in the ordinary text elsewhere.

## Data (ZL3b, as on main)

- **Ring signs:** every distinct sign in `f57v.3`, first reading kept where the transcribers give two;
  each `@nnn;` counts as one sign.
- **Rest of the book:** every text line of every folio except f57v, read the same way (comments removed,
  first reading kept). Paragraph text = loci whose code starts with P.

## Counts

For each ring sign: (a) how many times it occurs in the rest of the book, (b) how many times in paragraph
text, (c) on how many folios.

## Decision

- **Shared signs (fits a key):** every ring sign occurs in paragraph text elsewhere.
- **Own sign set (does not fit a key):** at least half of the ring signs occur nowhere outside f57v,
  apart from the transcribers' cross-references to f57v on f66r.
- **Mixed:** anything else. Signs that are missing elsewhere are then listed.

This is a description, not a significance test. It cannot show the ring IS a key; it can only show whether
its signs belong to the book's ordinary writing.

---
Amendments (dated, below this line only):

**2026-12-16, results** (`analyses/f57v_ring_test.py`; report `output/f57v_ring_report.md`). The ring is 72
signs, 18 distinct. **Mixed.**
- 12 of 18 are ordinary signs of the main text (o, l, d, r, k, t, y, c, p, m, f and the rarer x).
- 5 occur nowhere else in the book apart from f66r: @169, @170, @171, @172 and the variant reading I.
  @169 and @172 do appear once each on f66r, in its column of single signs; f66r is the other half of the
  same bifolium as f57v.
- One more, v, is in the ring 8 times but only once in the rest of the book (f3r, "vor").
So two thirds of the ring is the book's ordinary alphabet, and one third is signs found only on this sheet.
That is not the "own sign set" outcome; it fits a partial sign list, but cannot show the ring is a key.
