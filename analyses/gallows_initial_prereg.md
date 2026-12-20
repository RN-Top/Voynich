# Does the tall first letter match the sound the plant's name starts with? (pre-registration)

Date: 2026-12-19. Written and committed before the test is run.

## Where the idea came from (seen first, so not part of the test)
The five pages where two published lists agree (published-IDs test) open with:
f2r `kydainy` = Centaurea, f9v `fochor` = Viola, f17v `pchodol` = Bryonia (Tamus/Dioscorea), f18r `pdrairdy` = Aster,
f1v `kchsy` = Atropa/Solatrum. Three of them hint that the opening gallows sign matches the first sound of the
Latin name: `k`→C(entaurea), `f`→V(iola), `p`→B(ryonia). Two don't (`p`→Aster, `k`→Atropa/Solatrum).
These five pages are **excluded** from the test below.

## Rule (fixed now)
Opening gallows of the herbal page's first word (`cth ckh cph cfh` count as their inner gallows t, k, p, f):
- `p` → name starts with **p or b**
- `t` → name starts with **t or d**
- `k` → name starts with **c, k, g or q**
- `f` → name starts with **f or v** (also "ph")
Pages whose first word has no opening gallows are left out. Name = first word of the published name, lower-cased.

## Tests
1. **Sherwood's names** (all herbal pages with a Sherwood name, minus the five above).
2. **Ethel Voynich / Petersen names** (same, minus the five above).
Statistic = number of pages that fit the rule. Null: 10,000 shuffles of the names among the tested pages
(seed 20261219), one-sided. Holm-corrected together. **Each supported if its Holm p < 0.05.**

## Caution stated now
Modern botanical names (Sherwood) often differ from medieval names, which weakens test 1; a pass on either list would
need checking against medieval names and Touwaide's identifications before it means anything.

---

## Results (added after the run, 2026-12-19)
Script: `analyses/gallows_initial_test.py`. Report: `output/gallows_initial_report.md`.

| Test | Pages | Fit | Chance | Holm p | Pass |
|---|---|---|---|---|---|
| 1. Sherwood's names | 99 | 16 | 12.4 | 0.25 | no |
| 2. ELV / Petersen names | 23 | 5 | 3.2 | 0.25 | no |

**Decision: not supported.** Both lists lean the right way (16 vs 12.4; 5 vs 3.2), but neither is near the bar.
The three-of-five pattern on the agreed pages looks like chance. Can be re-run if Touwaide (or medieval names) gives
a better list.
