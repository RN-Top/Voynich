# Pre-registration: open-ended search for links between the herbal drawings and their text

Committed 2026-12-17, **before** any image measurement is compared with any text. Amend only below the line.

## Idea (the project author's)

Text and pictures form one system. Instead of guessing which part of a drawing goes with which part of the
text, measure many things about every drawing and many things about every page's text, let the search find
the strongest links on half the pages, and confirm them on the other half.

## Images

Herbal pages from the project author's PDF of the Yale scans (image n on PDF page n + 1), 50 dpi, header and
black border cut off. **Paint** = pixels whose colour (CIE Lab a*, b*) lies more than 12 units from the page's
median colour (the parchment) and whose lightness L > 40. This detector was checked by eye on f3v, f6v, f9r,
f16r and f30v before this file was written (f3v mask: green leaves, blue flowers, red-brown root, nothing
else), using no text.

**14 image features per page:** share of paint that is red (hue < 25° or ≥ 330°), brown/yellow (25–70°),
green (70–180°), blue (180–270°), purple (270–330°); paint coverage of the page; vertical centre of the paint;
its height and width (share of the page); share of the paint in the bottom quarter of its own height (root
weight); number of blue blobs and of green blobs (connected areas ≥ 10 pixels); left–right imbalance of the
paint; edge density inside the paint (detail).

## Text

Paragraph text of the same page (ZL3b, words as in `plant_star_test.py`). **20 text features:** mean word
length; type/token ratio; share of words starting with qo; share of words ending in y, in dy, in n (aiin etc.);
and the share among all signs of: ch, sh, e, a, o, y, d, l, r, s, k, t, p, f (gallows and common signs).

## Search and confirmation

- Pages in book order; **discovery** = odd positions, **confirmation** = even positions.
- On discovery pages, Spearman correlation for all 14 × 20 = 280 picture–text pairs. The 10 strongest
  (by absolute value) go forward.
- On confirmation pages, each of the 10 is tested one-sided in its discovery direction; Holm over 10;
  **confirmed** if corrected p < 0.01.

## Known confounds, stated in advance

Pages differ in scribe (`$H`) and dialect (`$L`, Currier A/B), and both are known to go with how the text is
spelled; drawing style may go with them too. So any confirmed link is then checked on all pages with scribe
and dialect taken out (both features regressed on scribe and dialect dummies, Spearman of the residuals,
permutation p over 10,000 shuffles, seed 20261217). A link that survives (p < 0.01) is a **new picture–text
link**; one that does not is a **scribe/dialect effect** (real, but already known in kind).

---
Amendments (dated, below this line only):

**2026-12-17, results** (`analyses/image_text_open_test.py`; report `output/image_text_open_report.md`).
119 herbal pages (60 discovery, 59 confirmation). **None of the 10 strongest links is confirmed** (Holm p < 0.01).
- Closest: left–right imbalance of the painting vs share of words ending in -dy: r = −0.31 on discovery,
  −0.36 on confirmation, p = 0.0027, Holm 0.027 (misses). Four of the top ten involve left–right imbalance.
  -dy endings are much more common in Currier B, so this may be a dialect/scribe effect; untested because it
  did not pass.
- Colour itself (red, green, blue shares) showed no link that held up on the second half.
