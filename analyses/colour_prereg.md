# Pre-registration: are the colours of the plant drawings tied to the text?

Committed 2026-12-17, **before** any colour is measured. Amend only below the line at the end.

## Idea (the project author's)

Text and pictures form one system. If so, the paint on a herbal page should go with its words: pages whose
opening words are linked should be painted alike. Colour is measured by machine, so no one's judgement of
the drawing enters.

## Measurement

- Images: the project author's PDF of the Yale scans (`Full_voynich.pdf`, image n on PDF page n + 1), each
  herbal page rendered at 50 dpi; only the scan area is used (the PDF's printed header is cut off).
- A pixel is **painted** if saturation ≥ 0.30 and value ≥ 0.20 (HSV, 0–1). Painted pixels are sorted by hue:
  **red/brown** 0–30° and 330–360°, **yellow/tan** 30–70°, **green** 70–180°, **blue** 180–270°, other 270–330°.
- A page's **colour profile** = the shares of red, yellow, green and blue among its painted pixels, plus the
  painted share of the whole scan (5 numbers). Distance between pages = Euclidean distance of profiles.
- Known noise, accepted in advance: faint bleed-through from facing pages, parchment stains, and photo
  lighting. These blur colours at random; they cannot create a link with the words.

## Pages

Herbal-section pages (ZL3b section Herbal) that have an opening word and a whole-page image in the Yale list.
Fold-out pages shown only in part are left out.

## Tests

1. **Star groups.** The two groups of three pages tied to one star label each — koa (f3v, f6v, f13v) and
   poc (f16r, f19v, f27v). Statistic = mean colour distance within the two groups. Null: two disjoint random
   triples of herbal pages (10,000 draws, seed 20261217). One-sided: are the groups painted more alike?
2. **Whole herbal.** For all page pairs: mean colour distance of pairs whose opening words share an unusual
   chunk (as in `plant_star_prereg.md`) minus that of pairs that do not. Null: shuffle colour profiles among
   pages (10,000 times, seed 20261217). One-sided: are linked pages painted more alike?

p-values Holm-corrected for 2 tests; a test passes if corrected p < 0.01.

## Decision

**Supported** for a test that passes. Every page's profile is reported either way.

---
Amendments (dated, below this line only):

**2026-12-17, run invalid (measurement failure).** The pre-registered paint rule (saturation ≥ 0.30) did not
separate paint from parchment in these scans: parchment and tan roots have saturation ≈ 0.25–0.27 and hue ≈ 32°,
and the green leaves have saturation ≈ 0.25, so "painted" pixels were mostly parchment and green leaves read as
about 0% green (f3v: 1% green). The run's numbers (test 1 p = 0.12; test 2 p = 0.014, Holm 0.028; neither
passes) are kept in `output/colour_report.md` but are **not a valid test** of the idea. The question is taken up
again, with a measurement that is checked on sample pages before any text is involved, in
`image_text_open_prereg.md`.
