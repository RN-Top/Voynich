# Pre-registration: replicating the Czech verbose-cipher result

Committed 2026-12-16, **before** anything below is run. Amend only below the line at the end.

## What is being replicated

`verbose_prereg.md`: cipher C (vowels dropped, then each letter spelled with a Voynich sign group chosen by
its frequency rank and its position in the word) on modern Czech (FicTree) landed within the match threshold
on half B, narrowly. Its cautions: one Czech text, halves alike, groups taken from the Voynich, ten languages
raced.

## Changes, to make this a real second test

- **Direction reversed:** sign groups are built from **half B**, and candidates are judged on **half A**.
- **New Czech texts, none used before:** Old Czech — Lupáč New Testament (1440), Prague Bible (1488),
  Kraków BJ Rkp. 441 IV; modern Czech — CAC (mixed), CLTT (legal). Also modern FicTree again.
- **Fresh languages, none used before:** Slovak, Polish, Croatian, Slovenian, Spanish, Portuguese, Catalan,
  Romanian, Dutch, English, Finnish, Hungarian, Turkish, Latvian, Lithuanian. Vowels: a e i o u y (Latin
  script, diacritics removed).
- Everything else as in `verbose_prereg.md` (cipher C exactly; fingerprint; threshold recomputed over the round 3
  library plus all new candidates). Each new text also gets its no-language control.

## Decision

1. **Czech replicates** if at least 3 of the 5 new Czech texts land within the threshold on half A.
2. **Czech-specific** only if, in addition, the share of new Czech texts within the threshold is higher than the
   share of the 15 fresh languages within it. If fresh languages pass about as often, the fit belongs to the
   cipher family (vowel-dropped text spelled in positional sign groups), not to Czech.
3. All distances are reported.

---
Amendments (dated, below this line only):

**2026-12-16, results** (`analyses/verbose_replication_test.py`; report `output/verbose_replication_report.md`).
- Threshold 2.38. New Czech texts within it: **0 of 5** (Old Czech: Prague Bible 3.11, Lupáč 3.18, BJ 441 IV
  3.36; modern CAC 4.39, CLTT 4.61). **Czech does not replicate.** The round-1 Czech text itself, with the
  direction reversed, is now outside too (2.59).
- Fresh languages within it: 1 of 15 — Romanian, at 1.62, nearest of all 239 candidates. **Czech-specific: no.**
- Important: Romanian's **no-language control is also inside the threshold (2.21)**, and the Catalan and Spanish
  controls rank 4th and 5th overall. So this cipher family can make text that sits close to the Voynich's
  fingerprint from random letters alone. The closeness comes mostly from the cipher (the Voynich's own sign
  groups placed by position) plus the letter frequencies fed into it, not from any particular language.
- Conclusion: the round-1 "Czech" pass was not a Czech signal. What survives is narrower: a positional verbose
  system built from the Voynich's own sign groups reproduces much of its fingerprint, with or without a language
  underneath; this fingerprint test therefore cannot tell which language, if any, is inside.
