# Are the Voynich plant words built like Hildegard's secret plant names?

Pre-registration: `analyses/hildegard_prereg.md`.

## Positive control: Hildegard

Plant words 184, other words 826. Ending share: plants 0.1232 vs random 0.0876, p = 0.0013 → method works.
Most common plant endings: `-ia` (47), `-uz` (32), `-iz` (27), `-nz` (10), `-az` (9)

## Voynich

Herbal opening words 128; other paragraph openers 616.

| Test | Plant words | Other openers | p | Holm p | Pass |
|---|---|---|---|---|---|
| 1. Shared endings | 0.0779 | 0.0892 | 0.8954 | 1.0000 | no |
| 2. Shared beginnings | 0.0429 | 0.0710 | 0.9998 | 1.0000 | no |

**Decision: NOT SUPPORTED**

Most common endings in herbal opening words: `-in` (19), `-dy` (19), `-or` (19), `-ol` (10), `-ar` (8)
Most common beginnings (gallows dropped): `cho-` (13), `che-` (13), `sho-` (11), `she-` (8), `od-` (8)
