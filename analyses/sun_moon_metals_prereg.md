# Pre-registration: do sun and moon words turn up in the recipes? (gold = Sun, silver = Moon)

Written 2026-12-27, before any count of these words on recipe pages.

## Idea

In medieval pharmacy each metal had a planet: gold = Sun, silver = Moon. If the words written
around the Voynich sun and moon drawings name (or share a stem with) those metals, the recipe pages,
where ingredients are listed, should use them more than other star-section words.

## Source words (fixed now, from the ZL3b notes)

- **Sun:** the 17 lines radiating from the central smiling Sun on f67v1 (loci f67v1.13–f67v1.29, `@Ro`).
- **Moon:** the rings of text around a moon face: f68r1.37, f68r2.6, f68r3.22 (`@Cc`).
  (f68r3.1, the ring around the whole diagram, is not around the moon and is left out.)
- Word types (unique spellings), parsed with `plant_star_test.words_of`.

## Control words

All other word types from label and ring lines (`L`, `R`, `C` loci) on astronomical, cosmological and
zodiac pages (`$I` = A, C, Z), with the sun and moon lines removed. Types also in the sun/moon set are dropped.

## Target and statistic

- Target: recipe pages (`$I=S`, all Currier B). Paragraph and label lines.
- For each word type: hit = it appears at least once on a recipe page.
- Frequency for matching = count of the type **outside** recipe pages and outside the sun/moon lines.
- Statistic: share of sun/moon types that hit.
- Null: 10,000 matched control sets (seed 20261228). For each sun/moon type, draw one control type with
  the same frequency bin (0, 1, 2–3, 4–7, 8–15, 16+) and the same length (±1 letter), with replacement.
- p = share of control sets with a share ≥ the real one (one-sided, +1 / +1).
- One test. **Supported** if p < 0.05.

Also reported (description only): sun and moon separately, and the sun/moon words that hit, with
their recipe counts.

## Currier note

The star pages carry no Currier language; the target (recipes) is all B, and sun/moon words and
control words are compared on the same B target, so the test compares like with like.

## Limits

There are few source words (about 80 types), so the test is weak. A pass would show sun and moon words
are tied to the recipes; it would not show they mean gold and silver.

---
## Results

**Amendment, 2026-12-27, before any result was seen.** The first run stopped with an error: as
written, control words were counted on their own lines while sun/moon words were not, so 26 rare
sun/moon words had no possible match (the control pool had no words with count 0). Fix: the matching
frequency is the count on pages that are **neither recipe pages nor astronomical/cosmological/zodiac
pages** (`$I` not in S, A, C, Z), the same for both sets. If no control of the same length (±1) exists in
a bin, the length rule widens to ±2, ±3, then any length; such cases are listed in the report.
Nothing else changes.

**2026-12-27, results** (after the amendment; `analyses/sun_moon_metals_test.py`; report
`output/sun_moon_metals_report.md`).

- 78 sun/moon word types (57 sun, 22 moon). 56.4% of them appear on recipe pages.
- Matched star-section control words: 53.7% on average (95th percentile 59.0%).
- p = 0.28. **Not supported.**
- Sun alone 56.1%, moon alone 59.1%: both about the same as ordinary star-section words.

The sun and moon words that reach the recipes are mostly the book's everyday words (qokeey, daiin,
shey, cheey). No rare sun or moon word is concentrated in the recipes.
