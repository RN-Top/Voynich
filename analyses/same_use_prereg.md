# Do plants with the same medieval use have similar text? (pre-registration)

Date: 2026-12-19. Written and committed before the test is run.

## Idea
If the herbal text says what each plant cures, pages whose plants share a medieval use (eyes, pain, wounds...) should share
more vocabulary than pages whose plants have different uses. Erin's rule: compare A with A and B with B.

## Data
- Uses: `Data/reference/genus_medieval_use.csv` (coded before any text was compared), applied to Sherwood's genus for each
  herbal page (`published_plant_ids.csv`; same equivalences as before). Pages whose genus has no use code are left out.
- Text: ZL3b, all words on the page. Similarity of two pages = Jaccard of their word types.

## Test
Only pairs of pages in the **same Currier language**. Statistic = mean similarity of same-use pairs minus mean similarity
of different-use pairs. Null: 10,000 shuffles of the use codes among pages **within each language** (seed 20261219).
One-sided. **Supported if p < 0.05.**

## Limits stated now
The use codes are Claude's, from general knowledge; Sherwood's IDs are uncertain (other lists agree on only 5 of 28).
Both weaken the test. A pass would need checking with an expert's uses and names.

---

## Results (added after the run, 2026-12-19)
Script: `analyses/same_use_test.py`. Report: `output/same_use_report.md`. 59 pages (A 46, B 13).

Same-use pairs share 0.0868 of their words, different-use pairs 0.0829; p = 0.13. **Decision: not supported.**
It leans the predicted way but is not near the bar. With uncertain names (Sherwood) and Claude's use codes, a real effect
could be hidden; worth re-running with an expert's names and uses.
