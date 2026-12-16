# Pre-registration: three ways the f57v / f66r sheet could be a cipher key

Committed 2026-12-16, **before** any of the three tests below is run. Amend only below the line at the end.

## Background

`f57v_ring_prereg.md` found that the ring on f57v (locus `f57v.3`, one run of 18 signs written four times)
is two thirds ordinary signs and one third signs found only on this sheet (f57v + f66r, one bifolium).
f66r has a column of single signs (loci `f66r.16`–`f66r.49`, 34 entries) beside its paragraph text
(loci `f66r.50`–`f66r.81`, 32 lines). Here we act as if the sheet is a key, in the three ways keys were
usually written in the 1400s, and see whether any works. Readings, word splitting and rare-sign handling as in
`plant_star_test.py`. One ring unit, first reading kept: o l d r v x k m f @169 v t r @170 @171 y c @172.

## Test 1: table (sign beside text)

A table key puts a sign beside what it stands for. Pair column entry i with paragraph line i + s, for
shifts s = -3 … +3 (the exact line alignment is not in the transcription). Statistic T1 = largest number of
pairs, over the 7 shifts, in which the column sign occurs in the first word of its line. Null: shuffle the
column order (10,000 times, seed 20261216) and take the same maximum over shifts.

## Test 2: alphabet order

A key may list the cipher signs in alphabet order. Give the 18 ring positions the medieval Latin letters
a b c d e f g h i k l m n o p q r s in order, starting at each of the 18 positions, read forwards and
backwards (36 readings). A sign that appears twice takes the letter of its first appearance in that reading.
Decode every Voynich word type (length 2 or more, outside f57v) made only of ring signs. Score = share of those
word tokens that decode to a word found in the Latin reference texts (`Data/reference/latin_*.txt`).
T2 = best score over the 36 readings. Null: shuffle the ring's 18 positions (2,000 times, seed 20261216) and
take the best score over the same 36 readings.

## Test 3: nomenclator (signs for whole words)

A nomenclator gives signs that stand for whole words, so they are written standing alone. T3 = share of all
occurrences of the 16 distinct ring signs in paragraph text (outside f57v) that are one-sign words.
Null: the same share for 16 signs drawn at random from all signs found in the book (10,000 draws, seed
20261216).

## Decision

p-values are corrected for three tests (Holm). A test **works** if its corrected p < 0.01. Every result is
reported, whatever it is.

---
Amendments (dated, below this line only):

**2026-12-16, results** (`analyses/key_tests.py`; report `output/key_tests_report.md`). None works.
- Test 1, table: 11 pairs at the best shift vs 11.9 by chance; p = 0.85 (Holm 0.93).
- Test 2, alphabet order: 29.5% of decodable tokens become Latin words vs 25.4% for shuffled rings;
  p = 0.31 (Holm 0.93). The best reading happens to be the ring as written (o = a, l = b, d = c …), but its
  "Latin" is short fragments like *ab*, *ad*, *cab*, which shuffled rings produce about as often.
- Test 3, nomenclator: 0.80% of ring-sign uses stand alone vs 0.92% for random signs; p = 0.35 (Holm 0.93).
  The four signs found only on this sheet (@169–@172) never occur in paragraph text at all, so they cannot be
  word-signs used in the book's text.
