# Reference texts

Plain lowercase word lists, used as known-direction baselines by `analyses/backwards_test.py`.
All are public domain. HTML/wiki markup and numbers were stripped; nothing else was changed.

| File | Text | Source |
|---|---|---|
| latin_caesar.txt | Caesar, *De bello Gallico* I–III (classical Latin) | thelatinlibrary.com/caesar/gall1–3.shtml |
| latin_isidore_plants.txt | Isidore, *Etymologiae* XVII, on plants and farming (early medieval Latin) | thelatinlibrary.com/isidore/17.shtml |
| latin_bede.txt | Bede, *Historia ecclesiastica* I–II (medieval Latin) | thelatinlibrary.com/bede/bede1–2.shtml |
| italian_dante.txt | Dante, *Inferno* cantos I–XX (early Italian) | it.wikisource.org, Divina Commedia/Inferno |

German was planned but Wikisource serves the Grimm texts through page transclusion, so no clean
copy could be fetched. That is noted as a limit in the report.

## Added 2026-12-16 (fingerprint comparison, round 2)

First 30,000 words (Coptic: all 15,198) of the `# text` lines of Universal Dependencies treebanks
(github.com/UniversalDependencies, master branch, train files), lowercased, diacritics and vowel/cantillation
points removed, Hebrew maqaf split. Licences are those of each treebank (mostly CC BY-SA).

| File | Treebank | Text |
|---|---|---|
| german_modern_gsd.txt | UD_German-GSD | modern German (web) |
| czech_fictree.txt | UD_Czech-FicTree | modern Czech fiction |
| hebrew_modern_htb.txt | UD_Hebrew-HTB | modern Hebrew news |
| hebrew_biblical_ptnk.txt | UD_Ancient_Hebrew-PTNK | Biblical Hebrew, consonants only |
| arabic_padt.txt | UD_Arabic-PADT | modern standard Arabic news |
| latin_medieval_aquinas_ittb.txt | UD_Latin-ITTB | Thomas Aquinas (medieval Latin) |
| oldfrench_profiterole.txt | UD_Old_French-PROFITEROLE | Old French |
| old_east_slavic_torot.txt | UD_Old_East_Slavic-TOROT | Old East Slavic (incl. Afanasy Nikitin) |
| coptic_scriptorium.txt | UD_Coptic-Scriptorium | Sahidic Coptic |
| ancient_greek_proiel.txt | UD_Ancient_Greek-PROIEL | Herodotus, New Testament Greek |

## Added 2026-12-16 (fingerprint round 3, pharmacy texts)

From PerseusDL/canonical-latinLit (github), notes and headers removed, lowercased, j→i, v/w→u, first 30,000 words.

| File | Text |
|---|---|
| latin_celsus_pharmacy_5_6.txt | Celsus, *De medicina* books 5–6: compound medicines, ingredient lists with weights (phi0836.phi002.perseus-lat4) |
| latin_pliny_remedies_20_27.txt | Pliny the Elder, *Natural History* books 20–27: remedies from plants (phi0978.phi001.perseus-lat2) |
| latin_apicius_recipes.txt | Apicius, *De re coquinaria*: recipes, all 15,905 words (phi2003.phi001.perseus-lat1) |

No digital text of the *Antidotarium Nicolai* could be reached from this workspace; Celsus 5–6 is the closest
available Latin pharmacy text.

## Added 2026-12-16 (verbose cipher replication)

**Old Czech** (manual line transcriptions, PAGE XML, github.com/HTR-School-Vienna, CC BY-SA 4.0); line-end
breaks marked ¬ joined, long s (ſ) written s, lowercased, diacritics removed, first 30,000 words:
- czech_old_1440_lupac_nt.txt — New Testament of Martin Lupáč, 1440 (2023--medieval-czech)
- czech_old_1488_prague_bible.txt — Prague Bible, printed 1488 (2024--medieval-czech)
- czech_old_bj441iv.txt — Kraków, Biblioteka Jagiellońska Rkp. 441 IV (2025--medieval-czech)

**Universal Dependencies** (as before, first 30,000 words of `# text` lines; Czech CLTT has 12,015):
czech_cac, czech_cltt_legal, slovak_snk, polish_pdb, croatian_set, slovenian_ssj, spanish_ancora,
portuguese_bosque, dutch_alpino, finnish_tdt, latvian_lvtb, catalan_ancora, english_ewt, romanian_rrt,
hungarian_szeged, turkish_imst, lithuanian_alksnis.

## Added 2026-12-17 (chant comparison)

From the Latin Library mirror at github.com/cltk/lat_text_latin_library (lowercased, j→i, v/w→u, letters only):
- latin_psalms_vulgate.txt — Vulgate Psalms (bible/psalms.txt), first 30,000 words
- latin_hymns.txt — Latin hymns and carols (hymni.txt), *Dies irae* (diesirae.txt) and Ambrose's hymns
  (ambrose/hymns.txt), all of it (about 2,900 words)
No collection of medieval healing charms was reachable from this workspace; psalms and hymns stand in as
sung/recited texts.

## Added 2026-12-17 (English)

- oldenglish_metrical_charms.txt — the twelve Anglo-Saxon *Metrical Charms* (incl. the Nine Herbs Charm), one line per
  verse line, from github.com/cltk/old_english_text_sacred_texts (json/). About 2,700 words: real medieval healing charms.
- middleenglish_lanfrank_surgery.txt — Lanfrank's *Science of Cirurgie* (Middle English, c. 1400), first 30,000 words;
- middleenglish_mandeville_travels.txt — *Mandeville's Travels*, Egerton version (Middle English), first 30,000 words;
  both from github.com/cltk/middle_english_text_cmepv (Corpus of Middle English Prose and Verse).
Lowercased, diacritics removed; þ, ð, æ, ȝ kept as letters.

## Added 2026-12-17 (medical vs non-medical Middle English)

From github.com/cltk/middle_english_text_cmepv (cltk_json), first 30,000 words each (lowercased, diacritics removed):
medical/practical — me_med_arderne_fistula (John Arderne, treatises on fistula, c. 1376), me_med_quinte_essence
(*The Book of Quinte Essence*, c. 1460), me_med_secreta_secretorum (*Secreta secretorum*), me_med_cookery_books
(*Two Fifteenth-Century Cookery Books*, Harley 279 and 4016); non-medical prose — me_non_brut_chronicle (*The Brut*),
me_non_gesta_romanorum, me_non_wyclif_sermons (Wyclif, sermons), me_non_alphabet_of_tales (*An Alphabet of Tales*);
also me_astro_chaucer_astrolabe (Chaucer, *Treatise on the Astrolabe*).

## Added 2026-12-18 (medical vs non-medical Greek)

From github.com/PerseusDL/canonical-greekLit (perseus-grc2 editions; notes and headers removed; accents removed;
Greek-letter words only), first 30,000 words each. Medical: grc_med_galen (Galen, *On the Natural Faculties*,
tlg0057.tlg010), grc_med_hippocrates (Hippocrates, *On Joints*, tlg0627.tlg010), grc_med_hippocrates_b (Hippocrates,
*Epidemics*, tlg0627.tlg006), grc_med_aretaeus (Aretaeus, *Causes and Signs of Chronic Diseases*, tlg0719.tlg002).
Non-medical: grc_non_thucydides (tlg0003.tlg001), grc_non_xenophon (tlg0032.tlg007), grc_non_plato (tlg0059.tlg034),
grc_non_plutarch (tlg0007.tlg112).

**lingua_ignota_roth.tsv** — Hildegard of Bingen's *Lingua Ignota* glossary (1,010 words, with Latin and German
glosses), after F. W. E. Roth's 1880 edition (refs are Roth's page,line). Taken from github.com/pannous/hieros,
`dicts/GLOSSAE_HILDEGARDIS.tsv`. The plant section (trees and herbs) runs from 401,18 (*abies*) to 403,66.

**published_plant_ids.csv** — published plant identifications per folio. `sherwood`: Edith Sherwood's IDs as tabulated
in the G. A. Sherman spreadsheet (julianbunn.org/Voynich/GA_Sherman_Voynich_Spreadsheet.htm; folios with two Sherwood
rows, f87v and f94v, left out). `elv_petersen`: Ethel Voynich's genus list, with Petersen/O'Neill's name where ELV gave
none (f16r hemp → kept as ELV "Aconitum"; f93r O'Neill's sunflower → Helianthus), from voynich.nu/extra/herb_oldid.html
(as summarised by a web fetch, so a few entries may be incomplete). Fold-out panels mapped: f90r → f90r1, f95v → f95v1.

**genus_medieval_use.csv** — main medieval medicinal use of each published genus, coded by Claude from general knowledge
of medieval herbal tradition (Dioscorides / Macer type uses), **before** any text comparison: D digestive (purge, liver,
stomach, worms), P pain/sleep/head/nerves, W wounds/skin, R cough/chest, U urinary/stones, J joints/swellings/bruises,
F women's/childbirth, E eyes. Genera with no clear single medieval use, or not known in medieval Europe, are left out.

**medieval_latin/** — 25 medieval Latin texts (medical, herbal, balneological, astrological and other prose/verse),
copied from github.com/Bystroushaak/lets_crack_voynich (`data/period/latin_*.txt`), who took them mostly from the
Corpus Corporum (mlat.uzh.ch). Their manifest, with each text's edition and source URL, is kept as
`medieval_latin/MANIFEST_source.md`. Includes the Trotula (*De passionibus mulierum*, 12th c.) and Hieronymus of
Viterbo's *De Viterbiensibus balneis* (c. 1352).
