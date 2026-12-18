# Pre-registration: do the bath pages repeat words like chanted texts?

Committed 2026-12-17, **before** this comparison is run. Amend only below the line at the end.

## Idea

The bath text repeats words close together, even inside one line (`bath_list_lines_prereg.md`), and has no fixed
phrases. Texts meant to be said or sung — charms, prayers, hymns — repeat words back to back ("veni, veni",
"sanctus, sanctus"). (The charm idea has been discussed on the voynich.ninja forum since December 2025.) Here the
bath pages are compared with recited Latin (Psalms, hymns) and with Latin prose and recipes.

## Measures (each text cut into lines: Voynich bath lines as written; Latin texts into 9-word lines)

1. **Back-to-back repeats:** share of adjacent word pairs that are the same word.
2. **Within-line clustering:** within-line repeats ÷ the same after shuffling all words among lines (1,000 shuffles).
3. **Back-to-back near-repeats:** share of adjacent pairs one letter apart.

## Texts

Voynich bath pages; recited Latin: Vulgate Psalms, Latin hymns (see `Data/reference/SOURCES.md`); written Latin:
Bede, Apicius, Celsus 5–6. Also the Voynich herbal and recipe pages.

## Decision

**Chant-like** if, on measures 1 and 2, the bath pages are at least as high as the lower of the two recited texts
**and** higher than all three written texts. Otherwise not supported. No real charm collection was available, so a
pass would point toward recited text in general, not charms in particular.

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/chant_test.py`; report `output/chant_report.md`).
**Not supported by the rule**, narrowly:
- Measure 1, back-to-back repeats: bath **11.8 per 1,000** pairs — far above written Latin (Bede 0.1, Apicius 0.6,
  Celsus 0.1) and between the recited texts (Psalms 2.4, hymns 16.8). This part fits recited text.
- Measure 2, within-line clustering: bath 1.58× chance — above Psalms (1.36) but **below Celsus 5–6 (1.85)**, whose
  ingredient lists cluster words inside lines. This is what fails the rule.
- Measure 3 (not part of the rule): back-to-back near-repeats, words one letter apart side by side: bath 35.2 per
  1,000, herbal 41.3, recipe pages 33.1 — against 2.0–9.4 for **every** Latin text, recited or written. This is the
  most distinctive feature, and neither chants nor prose show it.
- Limit: no collection of medieval healing charms was available; psalms and hymns stand in for recited text.
