# Do the recipe stars go with the i-stroke words? (pre-registration)

Date: 2026-12-19. Written and committed before the test is run.

## Idea
Every recipe paragraph (section S) has a small star in the left margin. Some stars are painted red, some are plain
outlines. If the stars mark something about the recipe (a dose, an amount, a kind of remedy), the recipe's text may
differ with the star type. The recipe pages are rich in i-stroke words (i-counts test), so the first question is
whether painted and plain stars go with different amounts of i-stroke words. Picture → text.

## Star coding (automatic, fixed now)
From the uploaded PDF images of the S pages. In the left margin strip, star blobs are found as dark-ink shapes;
each blob is called **painted** if enough of it is red paint (Lab colour), else **plain**. The detector is checked
by eye on a few pages before any text is joined, and the threshold fixed then. Stars are matched to recipe paragraphs
top to bottom (paragraphs start at `<%>` in ZL3b). **A page whose star count differs from its paragraph count is dropped.**

## Test
Per recipe: share of words that are i-stroke words (`i+[nrlm]`).
Statistic = mean share in painted-star recipes minus mean share in plain-star recipes.
Null: 10,000 shuffles of star type **within each page** (seed 20261219). **Two-sided** (no direction predicted).
**Supported if p < 0.05.**

## Also reported (no decision)
Recipe length (words) by star type.

## Amendment before any text was joined (2026-12-19)
The automatic detector failed the eye check on f103r: its margin strip caught the first letters of the text, and its
red threshold missed stars that are plainly red (28 blobs found for 18 stars). As with the plant-lean test, coding is
switched to **by eye**: Claude codes each star, top to bottom, as painted (P) or plain (O) from images of the left
margin only, and commits the codes before joining them to any text. Claude knew each page's paragraph count
(from ZL3b) when coding, which could nudge star counts; a page still drops if its count doesn't match.
f116v has no recipe paragraphs and is left out.

## Codes committed before joining to text (2026-12-19)
`output/recipe_star_codes.csv`. Coding rule fixed while coding, before any join: **R** = any red paint on the star
(red rays or a red centre dot), **O** = no red. Fully red stars are rare after f104r, so R/O is the only split with
enough of both. 10 pages kept (counts match), 13 dropped.
Seen while coding: on most pages the stars simply **alternate** R, O, R, O down the page. So star colour is mostly a
decorative rhythm, which makes a content link unlikely; the test is run as planned anyway.

---

## Results (added after the run, 2026-12-19)
Script: `analyses/recipe_stars_test.py`. Report: `output/recipe_stars_report.md`. 131 recipes on 10 pages.

i-stroke share: red-marked stars 0.252, plain 0.248; p = 0.80. **Decision: not supported.**
Recipe length is also the same (35 vs 34 words). Together with the R-O-R-O alternation seen while coding, the star colour
looks like page decoration, not a mark of dose or kind.
