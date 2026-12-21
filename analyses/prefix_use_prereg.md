# Do plant pages that open with the same start share a medieval use? (pre-registration)

Date: 2026-12-20. Written and committed before the test is run.

## Idea (Erin)
The three "poc" pages open with `pocheody` (f16r, hemp), `pochaiin` (f19v), `pochof` (f27v). If a shared opening marks
a shared **use** (e.g. "for pain") rather than a name, then across the herbal, pages whose first words share their start
should have plants with the same medieval use more often than chance.

## Data
- Plant pages with a Sherwood genus that has a use code (`Data/reference/genus_medieval_use.csv`, coded before any of
  these tests; 59 pages). First word of the page's first paragraph (ZL3b), split into signs with the fingerprint rule.
- **Same start** = the first 3 signs are identical (e.g. `p o ch`).

## Test
Statistic = share of same-start pairs whose plants have the same use code.
Null: 10,000 shuffles of the use codes among the 59 pages (seed 20261220). One-sided.
**Supported if p < 0.05.** If there are fewer than 5 same-start pairs, the test is reported as too small to decide.

## Limits stated now
Sherwood's names agree with other lists only rarely, and the use codes are Claude's general-knowledge calls; both weaken
the test. f19v and f27v are not in it (Draba and Dianthus have no use code).

---

## Results (added after the run, 2026-12-20)
Script: `analyses/prefix_use_test.py`. Report: `output/prefix_use_report.md`.
60 pages (one more than the 59 stated, because the genus equivalences add f9v Viola), 36 same-start pairs.
Same use: 0.111 vs chance 0.191; p = 0.94. **Decision: not supported.** Pages that open alike do not share a medieval use
(under Sherwood's names and Claude's use codes). Side note: the three "poc" pages all open with `poch-`
(`pocheody`, `pochaiin`, `pochof`).
