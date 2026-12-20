# Gallows-initial test, medieval names only (pre-registration)

Date: 2026-12-19. Written and committed before the test is run.

## Why
The gallows-initial test (Holm 0.25) used modern botanical names; many (Perovskia, Telfairia, Trientalis) were coined
long after the Voynich. Erin asked to re-run with names a medieval reader would use. Claude has seen which pages fit
in the first run; the filter below is mechanical, so that knowledge can't steer it.

## Filter (fixed now)
A page is kept only if its published genus is **attested in classical/medieval Latin plant writing**: some word in
`Data/reference/latin_pliny_remedies_20_27.txt` (Pliny, Natural History 20–27) or `latin_isidore_plants.txt`
(Isidore, Etymologies, plants) starts with the genus's first 5 letters (the whole genus if it has 5 letters or fewer),
case ignored. Same equivalences as before (cyanus→centaurea, violaceae→viola, tamus→dioscorea).

## Test
Same rule, statistic, null and exclusions as `gallows_initial_prereg.md` (five anchor pages left out; 10,000 shuffles,
seed 20261219), run on the kept pages of each list. Holm over the two lists. **Each supported if Holm p < 0.05.**

---

## Results (added after the run, 2026-12-19)
Script: `analyses/gallows_initial_medieval_test.py`. Report: `output/gallows_initial_medieval_report.md`.

| Test | Pages kept | Fit | Chance | Holm p | Pass |
|---|---|---|---|---|---|
| 1. Sherwood (medieval-attested genera) | 44 | 4 | 3.8 | 0.57 | no |
| 2. ELV / Petersen | 15 | 4 | 2.6 | 0.41 | no |

**Decision: not supported.** With medieval-attested names only, the lean in Sherwood's list disappears (4 vs 3.8).
The rule is dropped. (The filter is mechanical and lets through a few odd stems, e.g. "rhododendrons", "chrysanthemum";
this does not change the outcome.)
