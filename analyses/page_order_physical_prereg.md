# Pre-registration: do the weak page seams fall where the binding is broken?

Committed 2026-12-17, **before** this test is run. Amend only below the line at the end.

## Idea

`page_order_prereg.md` found that facing pages on different leaves share vocabulary, but only half as strongly as
the two sides of one leaf, and listed weak seams. Physical evidence that does not come from the text says where a
seam *could* have been disturbed. The manuscript is made of quires (gatherings of folded sheets); ZL3b gives each
page's quire (`$Q`) and its position in the quire (`$P`).
- **Quire boundary:** the last page of one quire faces the first page of the next. If quires were put back in the
  wrong order, these seams are the ones broken.
- **Centre fold:** the middle two pages of a quire are on one sheet, written as one open spread. Unless the sheets
  inside the quire were re-nested, this seam is original.
- **Other seams inside a quire:** facing pages on two different sheets of one quire.

## Data and measure

Next-leaf seams from `page_order_prereg.md` (fNv → fN+1r, both pages with 30+ words, same section/dialect/scribe),
same similarity. Each seam's **excess** = its similarity minus the mean similarity of all page pairs in its
section/dialect/scribe group. Centre folds are taken only in quires whose middle positions are present
(16-page quires: H → I; quire M, 20 pages: J → K).

## Tests (10,000 shuffles of the seam labels, seed 20261218; Holm over 2; pass if corrected p < 0.01, one-sided)

1. **Quire-boundary seams have lower excess** than seams inside quires (centre and other together).
2. **Centre-fold seams have higher excess** than other seams inside quires.
Few seams fall in the first two classes, so the tests have little power; the excess of every seam is listed.

---
Amendments (dated, below this line only):
