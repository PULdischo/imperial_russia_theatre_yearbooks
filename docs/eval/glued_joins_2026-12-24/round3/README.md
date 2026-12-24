# Glued joins, round 3 (2026-12-24)

**Status: APPLIED 2026-12-24 (RG "go ahead and promote, commit and push"): production bfcd5348 -> cab55221, = the tested copy (0 of 79 tables differ). The test (first on 47828fe1, again on bfcd5348) changed 5 tables: the 6 blocks, their passages, 1 dance, 1 mention offset; plus 4 stale unlinked «Жена» work mentions dropped, left over from the Repertoire 1890-91 work folds.**

RG: "search for the missed glued joins". Rounds 1-2 found joins marked by a capital letter. Round 3 looks for the rest:
`find_round3.py` (rare words that split into two common ones; punctuation with no space after it) and `filter_round3.py`
(tight rules: an inner ъ before anything but е/ю/я/ѣ/ё, which pre-reform spelling allows only at a word end; и/а glued
onto a word; a common word glued onto another). 15 spots (`spots.csv`, `worksheet.md`, J01-J15) were read on the scans
by a Claude helper, who also swept the two pages holding most of them (1894-95 MSK opera p021, 1897-98 MSK ballet p008)
and found 6 more (K01-K06). Claude checked the doubtful ones on the crops; RG read two (`rg_readings.csv`).

| Print has | Spots | Action |
|---|---|---|
| line break | J07-J14, K01-K06 | separator restored (the block's own line break, or a space where the block stores none) |
| thin space | J01 «Въ деревнѣ», J02 «съ нея», J03 «дитъ на», J05 «Въ танцахъ», J06 «и проч.» | space restored |
| set solid | J04 «Роливъэтомъ» (RG "Set solid"), J15 «съума» | left as stored |

J14's line also prints «предлагастъ» (the е without its crossbar): RG "Broken «е»", so «предлагаетъ» stays.

`draft_fixes.py` → `proposed_field_edits.csv`: 6 blocks, 19 separators, appended to `review_block_field_edits.csv`.

Side finds, not chased (query log 2026-12-24, "Glued joins round 3"): «объщ-» 20 / «объи-» 3 where the reviews more often
have «обѣщ-» 34 / «обѣи-» 6; «настъкомыхъ», «Силъвія», «открываютъся», «Патрикъѳвъ»; a garbled passage «расъзмака»; 17
commas/semicolons with no space after them; dropped hyphen line breaks on p021 b003 («сто-роны», «при-ближаются»,
«Слы-шенъ») and p008 b001 («ба-бочками») -- nothing run together there.
