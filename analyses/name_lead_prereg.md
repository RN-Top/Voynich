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
