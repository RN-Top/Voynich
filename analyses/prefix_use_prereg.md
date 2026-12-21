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
