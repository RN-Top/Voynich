# Following the "name written once" lead (pre-registration)

Date: 2026-12-18. Written and committed before the test is run.

## The lead
The Hildegard and names tests suggested that the first word on each herbal page is unusually varied and almost never
recurs elsewhere, like a name written once at the head of each plant's entry. This was seen after the fact, so it is
tested here with new, fairer comparisons. Currier A and B are always kept apart (Erin's rule).

## Data
ZL3b. Plant word = first word of the first paragraph on each herbal (H) page. Later openers = first words of the
**other paragraphs on herbal pages** (same section, same pages, same kind of position, but not the head of the entry).
Words are split into signs with the fingerprint rule.

## Test 1: is the plant word a one-off?
Measure: share of words that occur anywhere in the book outside their own page.
Null: for each plant word, a later opener of the **same Currier language and same length in signs** is drawn
(10,000 draws, seed 20261218). One-sided: plant words recur **less**.

## Test 2: does the word lead to a look-alike plant? (word → picture)
Take every pair (page X, page Y): both herbal, same Currier language, not within ±1 leaf, where X's plant word,
or X's plant word with its leading gallows dropped, occurs as a whole word in Y's text.
Measure: mean picture distance of these pairs (the 30 picture numbers of the star-look test, herbal single-page images).
Null: each Y replaced by a random herbal page of the same language, not X and not within ±1 leaf (10,000 draws).
One-sided: pairs look **more alike** than chance.

Tests 1 and 2 Holm-corrected together. **Supported if Holm p < 0.05.**

---

## Results (added after the run, 2026-12-18)
Script: `analyses/name_lead_test.py`. Report: `output/name_lead_report.md`.

| Test | Observed | Chance | Holm p | Pass |
|---|---|---|---|---|
| 1. Plant words recur elsewhere | 0.375 | 0.608 | 0.0002 | **yes** |
| 2. Word → look-alike plant | 8.57 | 8.50 | 0.89 | no |

**Decision: supported (test 1).** The first word of each herbal page recurs anywhere else in the book far less
often than later paragraph openers on the same pages, of the same writing style and the same length
(37.5% vs 60.8%). It holds in both styles (A 0.34, B 0.48, each below its matched openers' level).
So the head word of each plant entry is a near one-off, as a plant's name would be.

Test 2 failed: pages that share a plant's word don't look more alike. With the gallows dropped, many links come
from very common short words (`aiin`, `ol`, `or`), which swamps any signal (959 pairs).

Caution: the head of an entry could be special for another reason, e.g. extra flourishes added to the first word of
a section. The control (other paragraph openers on the same pages) removes ordinary "first word of a paragraph"
effects but not a possible "first word of an entry" habit. The name reading fits; it is not the only reading.
