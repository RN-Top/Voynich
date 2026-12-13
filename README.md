# Voynich Manuscript Investigation

An open, testable study of the Voynich Manuscript (Yale Beinecke MS 408): its text and its pictures
together, with every claim checked against chance before it counts.

Investigation lead: Erin Rae Toppe
Independent review: Juan Gabriel Molina

**Status:** open investigation. **No decipherment is claimed.** No proposed reading has yet passed a
test on pages it was not built from.

**Preprint:** Toppe, E. R. (2026). *Voynich herbal pages share rare spellings with star labels* (Version 1.0).
Zenodo. [doi.org/10.5281/zenodo.25142669](https://doi.org/10.5281/zenodo.25142669)

**Reviewing this work?** Start at [FOR_REVIEWERS.md](FOR_REVIEWERS.md): each result with its
pre-registration, its report and the one command that reruns it.

---

## What holds up

1. **Plant pages are linked to star labels.** The opening words of the herbal pages share rare
   spellings with the star labels on f67r2 and f68r1–3: **14 of 128 against 4.5 expected
   (p = 0.0001)**. Pre-registered, rerun on the integrated file, and it survives Holm correction. Published as a
   [preprint](https://doi.org/10.5281/zenodo.25142669).
   Examples: *koaiin* (f3v) ~ *okoaly* (f68r1), *pocheody* (f16r) ~ *opocphor* (f68r2).
2. **The text has real structure.** Word order carries information; a word's ending predicts how
   the next word begins; -m / -am words sit at line ends far more than chance; pages on the same
   sheet of parchment share more vocabulary than other pages.
3. **It is not a simple letter-swap cipher.** 36 substitution variants in the style of Giovanni
   Fontana's cipher methods (one or several signs per letter; forwards, reversed or mirrored; into
   Latin, Italian or Venetian) do not decode the text, although the same solver recovers real Latin
   and Italian enciphered the same way at 94–100%.
4. **The text reads forwards.** Backward-reading hypotheses were tested and not supported.

## Tested and ruled out

| Idea | Result |
|---|---|
| **82.9% "pharmaceutical" decryption** (18 Nov 2026) | **Withdrawn.** A randomly scrambled key scores the same (mean 83.1%, 200 runs), because 161 of the key's 174 letter pairs map to four outputs that are all on the inventory. See [retracted/2026-11-18_82_percent/README.md](retracted/2026-11-18_82_percent/README.md). |
| **"Alchemical recipe" reading** (17 Nov 2026) | **Withdrawn.** Its "@-number codes" are the transliteration's markup for rare glyphs. See [retracted/README_2026-11-17_recipe.md](retracted/README_2026-11-17_recipe.md). |
| Plant pages match their sign's zodiac page (Thessalus plant list) | Not supported: 0 of 19 pairs, expected 0.11 |
| Words around the flower-like round diagrams (f69r, f69v, f70r2) match plant names | Not supported: 9 vs 18.7 expected |
| The rare piece *doa* of the Pleiades label *doaro* ties three herbal pages to f68r3 | Not supported: 4 vs 6.2 expected |
| Herb → star → body/remedy chains; labels in their own page's text | Not supported |
| Venetian and German glosses; zodiac labels as day names; 28 lunar mansions; Metonic cycle | Not supported |
| Irish (Ó hÍceadha) lexicon; Rhazes condition–cause–cure as distinctive | Not supported (independent review) |

## Open questions

- **Giovanni Fontana as author.** Padua physician and cipher writer (degrees 1418 and 1421), inside
  the parchment's radiocarbon range (1404–1438). Simple versions of his cipher methods are ruled
  out; that does not rule him out as author. A handwriting comparison and records from Padua would
  test it.
- **Which plants are on the star-linked pages.** The plant–star link cannot yet be read as words,
  because proposed plant identifications disagree. Comparing the drawings with labelled herbals from
  the same region and time (Carrara Herbal, BL Egerton 2020; Belluno herbal, BL Add MS 41623) is the
  next step.

## Data

- [`voynich_integrated.json`](voynich_integrated.json): every page in book order with its ZL3b text,
  labels, drawing type and Yale photo link(s); 227 pages and panels, about 39,000 words.
- [`voynich_control.json`](voynich_control.json): the same pages with words shuffled across pages,
  as a negative control. Any pattern claimed on the real file should be checked here too.
- Pre-registrations and test code are in [`analyses/`](analyses/), results in [`output/`](output/),
  and a running record in [`VALIDATION.md`](VALIDATION.md).

## How we work

- **Fix the test before running it.** The prediction, comparison and pass rule are committed first.
- **Keep every result.** Failed tests stay on record next to the ones that passed.
- **Check against a control.** Every pattern is compared with shuffled or random text.
- **A reading must predict.** A proposed meaning counts only if it works on pages it wasn't built from.

## Sources

- Transliteration: ZL3b by René Zandbergen and Gabriel Landini ([voynich.nu](https://www.voynich.nu))
- Images: Yale Beinecke Rare Book & Manuscript Library, MS 408
- App: https://voynich.streamlit.app/
