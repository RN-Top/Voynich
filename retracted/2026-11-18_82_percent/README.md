# Retracted: the 82.9% "pharmaceutical" decryption (18 November 2026)

Everything in this folder was added on or before 18 November 2026 under the claim that the Voynich
is "82.9% decoded as medieval pharmaceutical recipes" through a three-layer digraph system. That
claim is withdrawn. The files are kept, not deleted, so the reasoning and its mistakes stay visible.

## What the claim was

Each EVA word was decoded left to right: 174 letter pairs map to pharmaceutical abbreviations, six
letters (`s a l d o r`) stand for themselves, and six suffix letters stand for a form
(`y→SOL n→PUL m→UNG e→TIN i→EXT k→OLE`). A word "passed" if the decoded string split completely
into a 47-item inventory. On 5,098 words, 4,227 passed (82.9%).

## Why it was withdrawn

The numbers reproduce exactly (independent audit by Juan Gabriel Molina, 9 December 2026), but the
controls his review asked for show they do not come from the Voynich:

| Input (same 5,098 words, 47-item list) | Pass rate |
|---|---|
| Real key | 82.9% |
| Six suffix markers only, no digraph key | 6.3% |
| **Scrambled key** (same outputs reassigned at random, 200 runs) | **mean 83.1%, range 80.5–89.3%** |
| Random strings of Voynich letters, real key | 34.2% |

A scrambled key scores as high as the real one. The reason is in how the key was built: **161 of its
174 letter pairs map to just four outputs** (`ol` 68, `in` 35, `da` 33, `or` 25), all of which are on
the inventory, so almost any string parses as "pharmaceutical". For example `fachys` decodes to
`in ol or` and `ataiin` to `in in in`.

Other problems found in the audit:

- The 5,098-word test set is not a continuous span of the transliteration (lines are skipped and
  some letter groups dropped, e.g. ZL3b `cthres` appears as `res`), and the script that built it is
  not in the repository, so its folio coverage cannot be stated.
- No complete passage was ever read as a coherent recipe.
- Several abbreviations (e.g. *TIN* tincture, *EXT* extract) may be later than the 15th century; no
  historical sources were given for the inventory.
- `test_decryption.py` printed 0.0% because of a loader bug (a software defect, not a test result).

## What still stands

Nothing in this folder. The supported results are listed in the top-level [README](../../README.md)
and [FOR_REVIEWERS.md](../../FOR_REVIEWERS.md).
