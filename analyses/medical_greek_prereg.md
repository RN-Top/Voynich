# Pre-registration: medical vs non-medical writing in Greek

Committed 2026-12-18, **before** this test is run. Amend only below the line at the end.

## Why

`medical_group_prereg.md` found no medical advantage in Middle English (exact p = 0.20). The project author asked to
look beyond English. Greek is the other language with enough medical text reachable here.

## Texts (fresh; see `Data/reference/SOURCES.md`)

Medical (M): Galen, *On the Natural Faculties*; Hippocrates, *On Joints*; Hippocrates, *Epidemics*; Aretaeus, *Chronic
Diseases*. Non-medical (N): Thucydides; Xenophon; Plato; Plutarch. Two of the medical texts share an author; that is a
limit, noted in advance.

## Measure and decision

Exactly as `medical_group_prereg.md`: fingerprint distance (mean of the two Voynich halves), exact permutation over
the 70 splits; **supported** only if every medical text is nearer than every non-medical text (p = 1/70 = 0.014).
Descriptive: the English and Greek results pooled (medical minus non-medical, permutation within each language).

---
Amendments (dated, below this line only):

**2026-12-18, results** (`analyses/medical_greek_test.py`; report `output/medical_greek_report.md`).
- Greek: medical and non-medical texts are mixed together (4.93–5.19); the nearest is Plato. Non-medical minus
  medical −0.04, exact p = 0.73. **Not supported.**
- Pooled with Middle English (descriptive): p = 0.25. Across two languages, medical writing is not closer to the
  Voynich's statistics than other prose.
- Limit: no medieval Latin, Italian or German medical text in quantity was reachable from this workspace.
