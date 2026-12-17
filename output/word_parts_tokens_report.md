# Word-part dependence on running text

Pre-registration: `analyses/word_parts_tokens_prereg.md`.

- Voynich-parts table generator, 20 runs: mean 0.007, highest **0.010**
- Plain languages (37 texts): lowest **0.118** (latvian_lvtb), highest 0.306

- Voynich Currier A: **0.135** → NOT in between
- Voynich Currier B: **0.092** → in between
- Voynich herbal: **0.131** → NOT in between
- Voynich non-herbal: **0.089** → in between

**Decision: NOT CONFIRMED**

## Plain languages

| Text | Dependence |
|---|---|
| latvian_lvtb | 0.118 |
| slovenian_ssj | 0.119 |
| finnish_tdt | 0.119 |
| hebrew_modern_htb | 0.122 |
| slovak_snk | 0.131 |
| lithuanian_alksnis | 0.131 |
| croatian_set | 0.146 |
| old_east_slavic_torot | 0.146 |
| arabic_padt | 0.150 |
| latin_bede | 0.155 |
| portuguese_bosque | 0.158 |
| hungarian_szeged | 0.160 |
| turkish_imst | 0.160 |
| spanish_ancora | 0.163 |
| czech_cac | 0.164 |
| ancient_greek_proiel | 0.169 |
| romanian_rrt | 0.170 |
| czech_fictree | 0.185 |
| coptic_scriptorium | 0.185 |
| catalan_ancora | 0.189 |
| latin_pliny_remedies_20_27 | 0.192 |
| polish_pdb | 0.201 |
| german_modern_gsd | 0.202 |
| latin_caesar | 0.204 |
| czech_old_1440_lupac_nt | 0.206 |
| dutch_alpino | 0.208 |
| czech_old_bj441iv | 0.211 |
| italian_dante | 0.225 |
| oldfrench_profiterole | 0.231 |
| czech_old_1488_prague_bible | 0.232 |
| latin_celsus_pharmacy_5_6 | 0.233 |
| latin_isidore_plants | 0.239 |
| english_ewt | 0.250 |
| hebrew_biblical_ptnk | 0.252 |
| czech_cltt_legal | 0.284 |
| latin_medieval_aquinas_ittb | 0.303 |
| latin_apicius_recipes | 0.306 |

## Systems (descriptive)

| System | Dependence |
|---|---|
| Latin Bede | verbose 2-sign | 0.085 |
| Italian Dante | verbose 2-sign | 0.105 |
| GEN self-citation | 0.106 |
| Latin Bede | letters sorted | 0.117 |
| Latin Bede | positional verbose (cipher C) | 0.133 |
| Latin Bede | plain | 0.158 |
| Latin Bede | vowels dropped | 0.173 |
| Italian Dante | letters sorted | 0.177 |
| Italian Dante | plain | 0.222 |
| Italian Dante | positional verbose (cipher C) | 0.237 |
| Latin Bede | truncated | 0.245 |
| Italian Dante | truncated | 0.264 |
| Italian Dante | vowels dropped | 0.333 |
| Italian Dante | syllables as words | 0.451 |
| Latin Bede | syllables as words | 0.533 |
