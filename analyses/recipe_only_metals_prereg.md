# Pre-registration: can metals be found as "recipe-only" words?

Written 2026-12-27, before any count.

## Idea

A metal is not a plant, so its name should turn up in recipes but not in a plant-only herbal.
Before using this on the Voynich, check that it works on real medieval Latin.

## Part 1, control on Latin (the test)

- Recipe texts: `latin_platearius_practica.txt` + `latin_trotula.txt` (Salernitan medicine with recipes).
- Plant-only herbal: `latin_macer_floridus.txt` (De viribus herbarum).
- Words: lower case, `[a-z]+`, j→i, v→u.
- Metal/mineral words = types starting with: argent, ferr, plumb, stagn, stann, cupr, litarg, ceruss,
  cerus, uitriol, alum, sulphur, sulfur, mercur, arsenic, antimon, auripigment, calcant, aur
  (but not auri, auris, aure, aurem, auribus, aurium — ear words). The list of types found is printed.
- Recipe-only = appears in the recipe texts and **0** times in Macer.
- Statistic: share of metal types (in the recipe texts) that are recipe-only.
- Null: 10,000 sets of random recipe-text types matched one-to-one by recipe frequency bin
  (1, 2–3, 4–7, 8–15, 16+) and length (±1), seed 20261229. p one-sided (+1/+1).
- **Method works** if p < 0.05 (metals are more recipe-only than matched words).

## Part 2, Voynich (description only, no claim)

- Currier B only: recipe pages (`$I=S`) vs herbal B pages (`$I=H`, `$L=B`).
- List word types with at least 5 uses on at least 3 recipe pages and 0 uses on herbal B pages.
- If Part 1 fails, the list is reported but not read as metals.
- The list cannot say which words are metals; it gives candidates for non-plant ingredients only.

## Limits

Macer is verse and Practica/Trotula are prose, so many words differ for reasons of style.
Herbal B is small (32 pages), so many recipe words will miss it by chance.

---
## Results

**2026-12-27, results** (`analyses/recipe_only_metals_test.py`; report `output/recipe_only_metals_report.md`).

**Part 1 (Latin control): the method does not work.** 53 metal/mineral word types occur in
Practica + Trotula; 88.7% of them never occur in Macer. But matched ordinary recipe words are missing
from Macer 86.9% of the time (95th percentile 94.3%). p = 0.44. Almost every recipe word is "recipe-only"
against a small verse herbal, so being recipe-only does not single out metals, even in Latin where we know
the metals are there.

**Part 2 (Voynich, description only):** 84 words have at least 5 uses on at least 3 recipe pages and none
on herbal B. Because Part 1 failed, this list is **not** read as metals. Noted only as a description:
many of the top words begin with **lk-** (lkaiin, lkain, lkar, lky, lkchedy, lkeeey, lkchey, lkl) or
**qot-** (qotain, qoteey, qotey, qotam, qoteody).
