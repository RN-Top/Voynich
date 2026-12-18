# Pre-registration: open search for repeated phrases on the bath pages

Committed 2026-12-17, **before** this search is run. Amend only below the line at the end.

## Idea (the project author's)

No guess about what the bath text says. Let the search find any pair of words that sit next to each other more
often than their frequencies predict — a phrase, a formula like "it is good for", a fixed name — on half the bath
pages, and keep only what repeats on the other half.

## Data

ZL3b paragraph text (loci starting with P) of the bath section (`$I=B`, 19 pages, all Currier B, scribe 2), words as
in `plant_star_test.py`; pairs only inside a line. **Discovery** = bath pages at odd positions in book order,
**confirmation** = even positions.

## Search

On discovery pages, every pair of adjacent words (A then B) seen at least 3 times. Expected count = (number of A
in first slot) × (number of B in second slot) ÷ (number of adjacent pairs). Rank by observed ÷ expected; the top 20 go
forward.

## Confirmation

On confirmation pages, each of the 20: observed count vs expected (same formula, confirmation counts), one-sided
Poisson p; Holm over 20; **confirmed** if corrected p < 0.01.

## Scale

The same procedure on the herbal section (odd/even herbal pages), reported for comparison: real languages have many
fixed phrases, so the herbal count shows what "normal" looks like for this script.

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/bath_open_test.py`; report `output/bath_open_report.md`).
- **Bath: 0 of 20 phrases confirmed.** The strongest, *qokal dar*, appeared 3 times on discovery pages and 3 on
  confirmation pages (0.35 expected), p = 0.005, but Holm 0.11. No fixed phrase repeats across the bath pages.
- Herbal, for scale: 2 of 20 confirmed, *s aiin* and *or aiin*. Both are most likely word-break questions in the
  transcription (whether *saiin*, *oraiin* are one word or two), not phrases.
- So the bath text has no repeated two-word formula, and neither, really, does the herbal text: Voynich words combine
  far more loosely with their neighbours than words do in a phrase-building language.
