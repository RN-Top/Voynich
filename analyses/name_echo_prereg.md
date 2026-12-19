# Does the entry repeat its name? And do bath pages open with names too? (pre-registration)

Date: 2026-12-18. Written and committed before the test is run.

## Background
Herbal head words are near one-offs (name-lead test, Holm 0.0002), and this is special to plant pages
(page-start control, p 0.36 on non-plant pages). Pharmacy labels matched herbal head words once the leading gallows
was dropped. Idea: the head word = a heading mark (the gallows) + the name, and the entry may mention the bare name
again further down its own page, as herbals often repeat a plant's name.

## Test 1: does the entry echo its name?
Stem = the word with a leading gallows sign (`p t k f cth ckh cph cfh`) dropped; words without one are unchanged.
Measure: share of words whose stem occurs again as a whole word **elsewhere on the same page** (the word itself not counted).
Plant head words vs later paragraph openers on herbal pages, matched by Currier language and length in signs
(10,000 draws, seed 20261218). One-sided: plant head words are echoed **more**.

## Test 2: do bath pages open with a one-off too?
Name-lead test 1 method on bath (B) pages only: page-first word vs later openers on bath pages, same language and length,
share recurring anywhere outside the own page. One-sided: page-first words recur **less**.
(Only about 19 pages; only a strong effect can show.)

Tests 1 and 2 Holm-corrected together. **Each supported if its Holm p < 0.05.**

---

## Results (added after the run, 2026-12-18)
Script: `analyses/name_echo_test.py`. Report: `output/name_echo_report.md`.

| Test | Observed | Matched | Holm p | Pass |
|---|---|---|---|---|
| 1. Head word's stem echoed on own page | 0.142 | 0.210 | 0.99 | no |
| 2. Bath page-first word recurs elsewhere | 0.368 (19 pages) | 0.483 | 0.33 | no |

**Decision: neither supported.** The entry does not repeat its head word, even without the gallows; it repeats it
*less* than other openers get repeated. The bath lead does not reach significance on 19 pages.

Note, no decision: a name used only in the heading and not repeated in the body is normal in medieval herbals
(Pseudo-Apuleius-type entries name the plant in the title and then say "this herb"). So test 1 failing does not rule
out the name reading; it rules out the "heading mark + name repeated in the text" version of it.
