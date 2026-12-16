# Pre-registration: open-ended fingerprint comparison — what kind of system does the Voynich text resemble?

Committed 2026-12-16, **before** anything below is computed. Amend only below the line at the end.

## Idea

Earlier tests each asked one yes/no question about one guess. This one guesses nothing: it measures the text's
statistical fingerprint and ranks many kinds of text — plain languages, languages put through different
cipher and shorthand methods, and non-language generators — by how close each is to the Voynich. Everything
used is invariant to swapping one sign for another, so a simple substitution cipher has the same fingerprint
as its plain text.

## Texts

- **Voynich:** paragraph text (loci starting with P) of ZL3b, read as in `plant_star_test.py`, with
  ch, sh, cth, ckh, cph, cfh and each `@nnn;` counted as one sign. Split into **half A** (1st, 3rd, 5th …
  folio in file order) and **half B** (the others).
- **Base languages available offline:** Latin (Bede, Caesar, Isidore on plants) and Italian (Dante), from
  `Data/reference/`. No German, Czech, Hebrew or Arabic text is available in this workspace; that is a limit.
- **Candidates** = each base text × each of these 11 methods (random choices seeded 20261216):
  1. plain; 2. vowels dropped (except at word start); 3. truncation (words over 5 letters → first 3 + last);
  4. verbose cipher, every letter → a fixed 2-sign code; 5. verbose, vowels → 1 sign, consonants → 2 signs;
  6. homophonic, every letter → one of 3 signs at random; 7. syllables written as separate words;
  8. letters of each word sorted alphabetically; 9. each word reversed; 10. a null sign inserted at random
  in 20% of positions; 11. spaces removed and the text re-split every 4–6 letters at random.
  Plus three non-language generators: 12. self-citation (each word copies one of the last 100 words, changing
  one letter 60% of the time, new random word 5%); 13. random letters with random word lengths 2–8;
  14. table generator (each word = random prefix + middle + suffix from a fixed table of 3 × 12 syllables).

## Fingerprint (per 4,000-word window, averaged over all non-overlapping windows)

Mean and spread of word length (in signs); sign entropy h1; conditional sign entropy h2 (word boundaries
included); type/token ratio; share of types seen once; word entropy; rate of a word repeated exactly next to
itself; rate of next-door words differing by one sign; entropy of the first sign; entropy of the last sign.
Each feature is standardised by its spread across all texts; distance = Euclidean.

## Decision

1. Rank all candidates by distance to Voynich half A. Report the full ranking.
2. **Confirmed** if half A's nearest candidate is also among the 3 nearest to half B.
3. **Close match** only if that distance is no larger than the 95th percentile of window-to-window
   distances inside single candidate texts (how much one text varies with itself). Otherwise the nearest
   kind is reported as "nearest, but not a match".
This points toward a family of systems. It decodes nothing.

---
Amendments (dated, below this line only):

**2026-12-16, results** (`analyses/fingerprint_test.py`; report `output/fingerprint_report.md`). 47 candidates.
- Nearest to half A: plain Italian (Dante), 3.93. Confirmed on half B (nearest there is Dante truncated, with
  plain Dante tied at 3.87). **Confirmed: yes. Close match: no** — the match threshold is 2.21, and every
  candidate is 3.9 or farther. The two Voynich halves are 0.15 apart, so the text is very consistent with itself.
- The top of the ranking is a near-tie (3.93–4.00): plain Italian, truncated Italian, Latin with vowels
  dropped, Latin with letters sorted. No single family stands out.
- What sets the Voynich apart from everything tested: its signs are far more predictable (h2 2.2, every
  candidate 2.45 or higher); the same word repeats next to itself about ten times as often (0.9% vs 0.1% at
  most); next-door words one sign apart are about twice as common (4.2% vs 2.4% at most); and word endings
  are much less varied (last-sign entropy 2.5 vs 2.6–3.6).
- Limits: only Latin and Italian were available as base languages, and abbreviation was simulated simply.
