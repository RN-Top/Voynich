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
