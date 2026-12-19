# Do the plant names turn up where ingredients are discussed, within one writing style? (pre-registration)

Date: 2026-12-18. Written and committed before the test is run.

## Why a second test
The names-in-recipes test failed, but it mixed writing styles: most herbal pages are Currier A, the recipes are
Currier B. Erin's rule (2026-12-18): **only compare A with A and B with B.** This test is designed after seeing
that result, which is stated here openly; it is a new test with its own plan, not a rescue of the old one.

## Data
ZL3b. Plant words = first word of the first paragraph on each herbal (H) page. Comparison words = first words of
all other paragraphs, from the same Currier language, excluding the target section. Each page's language is its `$L` value.

**Test A (Currier A):** herbal A plant words vs other A paragraph openers (not from the pharmacy section).
Target text = all words of the **pharmacy section** (P: paragraphs and labels), which is Currier A and is where
ingredients are drawn and labelled.

**Test B (Currier B):** herbal B plant words vs other B paragraph openers (not from the recipe section).
Target text = all words of the **recipe section** (S), which is Currier B.

## Measure
Share of words that appear at least once, as a whole word, in the target text.
Null: 10,000 random same-size sets from the comparison words (seed 20261218), one-sided.
Tests A and B Holm-corrected together. **Supported if Holm p < 0.05.**

---

## Results (added after the run, 2026-12-18)
Script: `analyses/names_same_dialect_test.py`. Report: `output/names_same_dialect_report.md`.

| Test | Plant words found | Comparison found | Holm p | Pass |
|---|---|---|---|---|
| A: herbal A → pharmacy | 4 of 95 (0.042) | 0.253 | 1.00 | no |
| B: herbal B → recipes | 12 of 32 (0.375) | 0.455 | 1.00 | no |

**Decision: not supported**, in both writing styles. The plant words appear in the ingredient sections *less* often
than other paragraph openers.

Flaw noted: in test A the comparison pool had exactly 95 words, the same as the plant set, so every random draw was
the whole pool and the null had no spread. It does not change the outcome (0.042 is far below 0.253), but the A
p-value is not meaningful as a number.

Note, no decision: herbal page-opening words almost never recur anywhere else (4 of 95 in the pharmacy pages).
Together with the Hildegard lead (they are unusually varied), they behave like one-off words used only on their
own page: consistent with names given once, at the head of each plant's entry, and not reused as ingredients.
