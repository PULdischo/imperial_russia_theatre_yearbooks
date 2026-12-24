# Glued joins in the review text (2026-12-24)

RG 2026-12-24: "Yes, read them". Found while checking the doubles sweep's leads: words run together with no space.

## Search

`find_joins.py`: a lower-case letter (with an optional , or ;) run straight into a capitalised word, in production
review_block.csv text, verse blocks left out (fixed separately in `../verse_line_breaks_2026-12-24/`). 37 spots on
11 pages → `spots.csv`, `worksheet.md`. No person link is affected: 0 person mentions carry a glued join (the name
reader already splits them), so the fix is to the text only.

## Readings

Each join read on the scan by a Claude helper (`answers.csv`); the line breaks spot-checked and every "printed glued"
spot checked by Claude on the crops (checked by Claude).

| print has | spots |
|---|---|
| a line break (30) | G02–G16, G18–G23, G28–G36: name lists in narrow columns beside pictures |
| no space (6), stored as printed | G01 «Хлюстинъ;Селикъ», G17 «2-я,Тро-», G24 «Чумакова,Ѳе-», G25 «г-жиКрылова» (at most a hair space); G27 «сецъграфаАль-», G37 «г-жаЛень-» (glued in the justified column) |
| other (1) | G26: «взоромъ|Императорскаго» are not neighbours in print; the stored text interleaves the two column pieces round a picture (1897-98 MSK p007). A reading-order lead, not fixed here. |

Beside the spots, two «и|воспитанни-» joins (lower case into lower case, so missed by the search) also break across
lines in print: 1894-95 MSK p006 b003 «Тимоѳеева и / воспитанницы», 1899-00 SP p035 b003 «воспитанницы и / воспитанники».

## Draft

`draft_fixes.py` → `proposed_field_edits.csv`: 12 field edits, 32 separators (a stored line break where the block keeps
its printed lines, else a space); checked that removing them gives back the stored text exactly. In
`review_block_field_edits.csv`, committed 30bcc41.

## Leads, not read

Glued joins the search could not see (lower case or Latin into the next word, or after punctuation), noticed in the
same blocks: 1894-95 MSK p006 b007 «ивоспитанница Полякова», b008 «гг.Свѣтинскій 1-й»; 1899-00 SP p035 b005
«conciliationPierrot», b006 «Кякштъ;г-жи». Not searched corpus-wide.

## Test 2026-12-24 — copy of production fee4dad7, clean worktree at 30bcc41; NOT promoted

12 field edits applied; 5 of 79 tables differ: the 12 blocks and passages, 2 dance texts, and 4 new mentions the
glued text had hidden: «Крылова» (воспитанница, 1894-95 MSK p006 b003) → Крылова, Марія Ивановна (graduate 1894-95);
«Шишко» (воспитанница, b007) → Шишко, Евгенія Матвѣевна (graduate 1896-97), both by the pupil rule (RG 2026-11-07);
«Владимірова» (b003) unlinked; «Императорскаго» (1899-00 SP p035 b003) a theater mention, unlinked. No link lost;
alignment 0 shift blocks.

## APPLIED 2026-12-24 — production fee4dad7 → 4a05518f (RG "Yes, promote")

Promoted from a clean worktree at 30bcc41 with hard stops (EXPECTED md5, no .wal, not open); backup
`outputs/backups/review_glued_2026-12-24/`. Production vs the tested copy: 79 tables, 0 differ; alignment 25,900 links,
0 shift blocks; no .wal.

**Note 2026-12-24:** 1899-00 SP p035 b002 already had an act/scene-marker text edit; two chained edits on one block
stop a re-run, so the glued-join line breaks were folded into that row (one edit, stored text → final text) and the
separate row removed (`proposed_field_edits.csv` keeps it as drafted).
