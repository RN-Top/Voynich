# Do -dy words sit in fixed places?

Pre-registration: `analyses/dy_position_prereg.md`. 3902 lines (4+ words); 292 recipe entries.

| Place in line | -dy words | Expected after shuffling | Ratio |
|---|---|---|---|
| first word | 524 | 684 | 0.77 |
| second word | 640 | 684 | 0.94 |
| middle | 4448 | 4182 | 1.06 |
| last word | 624 | 685 | 0.91 |

Recipe entries: -dy share in the first 3 words 0.196, in the rest 0.187.

| Test | Statistic | p | p (Holm) | Result |
|---|---|---|---|---|
| 1 Line position | chi-square 62.7 (shuffled mean 2.2) | 0.000999 | 0.002 | SUPPORTED |
| 2 Entry start vs rest | +0.009 (shuffled mean +0.014) | 0.746 | 0.746 | NOT SUPPORTED |
