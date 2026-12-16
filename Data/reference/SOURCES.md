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
