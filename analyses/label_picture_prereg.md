# Do pharmacy labels point to the right plant picture? (pre-registration)

Date: 2026-12-18. Written and committed before any picture is looked at for this test.

## Idea
If a label beside a drawn root or leaf on a pharmacy page is the name of a plant, and the herbal
pages give that same name as their first word, then the labelled drawing should look like the
plant on that herbal page. Picture → word → picture.

## Matches (fixed before looking at pictures)
Found from the text alone (ZL3b, labels `L*` on section P pages; first paragraph word on section H pages).
No label equals a herbal first word exactly. 115 of 128 herbal first words start with a gallows sign
(`p t k f cth ckh cph cfh`), so the rule is: **label = herbal first word with its first gallows sign removed.**
The one-letter label `y` is dropped as too short. That leaves 9 labels:

| Pharmacy page, line | Label | Herbal page(s) |
|---|---|---|
| f89r2.10 | shol | f8r, f11r, f28v |
| f89r2.19 | cheody | f41v |
| f89v2.12 | chody | f5r, f95v2 |
| f99v.3 | chy | f50v |
| f99v.28 | chor | f19r, f21r, f52v |
| f100r.5 | char | f36v |
| f102v2.3 | oror | f15v |
| f102v2.4 | chor | f19r, f21r, f52v |
| f102v2.11 | cheor | f90v1 |

## Method
1. **Find the item.** On the pharmacy page image (uploaded full PDF; Yale image n = PDF page n+1),
   find the drawn item that carries the label, by reading the label and using the label order in ZL3b.
   If the label can't be found with confidence, the item is dropped. Drops are recorded before any lineup is made.
2. **Lineup.** For each kept item, a script makes a sheet: the pharmacy item, and 4 herbal plants
   labelled A–D in shuffled order (seed 20261218). The 4 are all the matching herbal page(s) plus
   random other herbal pages to make 4. Herbal pages are shown small (500 px tall) so their text
   can't be read, only the plant.
3. **Pick.** Claude picks the plant that looks most like the item (root, leaf shape, overall form),
   for every sheet, and the picks are committed before the answer key is opened.

## Test
A hit = the pick is a matching page. Chance per sheet = (number of matching pages) / 4.
p = exact chance of getting at least that many hits (Poisson-binomial). **Supported if p < 0.05.**

## Limits stated up front
Claude makes the picks and has seen herbal pages before; the herbal page names are hidden and the
text is too small to read, but this is not as strong as an outside judge. Few items (at most 9),
so only a strong effect can show.

## Amendment before any lineup was made (2026-12-18)
Items found on the pharmacy pages (recorded before any lineup sheet existed):
- f99v.28 `chor`: **dropped.** The label sits between the 2nd and 3rd drawings of that row, and the row has
  6 labels for 5 drawings, so it can't be tied to one drawing with confidence.
- The other 8 were found. f99v.3 (`otor…chy`) and f100r.5 (`sar,char…daiindy`) are split around a drawing's
  stem, which ties them to that drawing. The fold-out labels (f89r2, f89v2, f102v2) were placed by reading the
  label and the ZL3b label order.
- Fold-out herbal pages: f90v1 is shown with Yale image 166 (the only f90v image). For f95v2 the image can't
  be chosen between Yale 171 and 172 without looking, so f95v2 is **removed** as a target for `chody`;
  that sheet keeps f5r as its one target (chance 1/4). This is the cautious choice.

## First run: invalid (2026-12-18)
The first lineup sheets showed the folio numbers written in the page corners (e.g. "19", "21", "11", "5").
Since the target pages are named in this plan, the numbers gave targets away, so the lineups were not blind.
Two pharmacy crops were also wrong (f89v2.12 cut off the drawing; f99v.3 too narrow). Claude had already looked
at 7 sheets and seen several target pages, so **Claude can no longer be the judge.** No picks from the first run count.

## Second run (changed before any second-run sheet was looked at)
- Page corners are covered (top-right and bottom-right) so folio numbers can't be read.
- The two crops are fixed (f89v2.12: y 660–1020, x 285–670; f99v.3: x 440–630).
- New lineup seed 20261219.
- **The judge is Erin Rae Toppe**, who hasn't seen the answer key or the target list's pictures in this
  arrangement. She picks A–D for each of the 8 sheets; her picks are committed before the key is opened.
  Everything else (scoring, p < 0.05) stays as planned.

## Judge's picks, committed before the answer key is opened (2026-12-19)
Erin Rae Toppe judged the second-run sheets: `output/label_picture/picks.json`.
**Sheet 6 was not judged:** before judging, Erin learned (from a literature search in chat) that its label is `oror`,
which Stephen Bax read as "juniper", so her pick there would not be blind. Sheet 6 is left out and the test is scored on
the other 7 sheets with the same rule (exact Poisson-binomial p, supported if p < 0.05).

---

## Results (added after the key was opened, 2026-12-19)
Script: `analyses/label_picture_test.py score`. Report: `output/label_picture_report.md`. Key: `output/label_picture/key.json`.

Hits: 2 of 7; expected by chance 2.75; p = 0.87. **Decision: not supported.**
Both hits were on sheets where 3 of the 4 plants were targets (`shol`, `chor`; chance 0.75 each). On the five sheets with a
single target, none was picked. So, judged by eye, a pharmacy label does not point to a plant that looks like its drawing.
Limits: only 7 sheets, one judge, and the pharmacy drawings are small parts (roots, leaves) set against whole plants.
Sheet 6 (`oror` → f15v, Bax's "juniper") remains unjudged.
