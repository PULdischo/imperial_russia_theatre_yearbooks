# PAUSED 2026-12-22: same-surname painters in the Designers explorer

RG paused this ("I'm not confident that I understand what we're doing here"). Nothing here is live. The explorer
(claude.ai/artifact/MsahpVcrfniHLHPamA8BAP) and its committed files are unchanged. No database change was made or proposed.

## The issue, in plain terms

Some Season Reviews quote the credits of an **earlier production** of a ballet, from before the Yearbook years. For example,
the 1893-94 Moscow review of «Конекъ-горбунокъ» quotes who painted the scenes of the 1866 staging: «"Облака" (2-я картина)—
г. Шеньяномъ».

Three of the surnames in those old lists, **Шеньянъ, Шангинъ, Кукановъ**, also belong to painters who have person records in
the database, credited for productions in the Yearbook years (1891-92 Moscow «Дочь фараона»).

RG's rulings (2026-12-22, in the "Designers and craftspeople database integration" session):
1. Credits for a pre-1890 staging stay **unlinked** ("Keep them unlinked"). A bare surname about 25 years earlier could be
   the same man, or a father or other relative in the same workshop.
2. A later review retelling a staging *inside* the Yearbook years is linked and flagged (1905-06 retelling of the 1891-92
   «Дочь фараона»: "Link and flag them").

So the database is consistent with RG's rulings. The question is only **how the explorer displays** the 7 unlinked pre-1890
credits:

| Printed | Review | Ballet |
|---|---|---|
| «Шеньяномъ» | 1893-94 MSK, p. 368 | «Конекъ-горбунокъ» |
| «Шеньяна» | 1901-02 MSK, p. 306 | «Конекъ-горбунокъ» |
| «Кукановымъ» | 1893-94 MSK, p. 368 | «Конекъ-горбунокъ» |
| «Кукановымъ» | 1901-02 MSK, p. 300 | «Конекъ-горбунокъ» |
| «Шангинымъ» ×2 | 1893-94 MSK, p. 368 | «Конекъ-горбунокъ» |
| «Шангина» | 1905-06 MSK, p. 228 | «Робертъ и Бертрамъ» |

## The two display options

- **A. As live now:** each of the three painters appears **twice** in the Designers table: once as the linked person, and
  once as a separate unlinked "earlier stagings only" entry under the printed forms («Шеньяна / Шеньяномъ» etc.).
- **B. The draft (RG asked for "something like this"):** no separate entries. Each painter's pop-up gets a dashed section,
  "Earlier staging, same surname, not linked", listing those credits, with a note that they are not identified with him and
  not counted. The table shows "+ n earlier-staging credits under the same surname, not linked" under his name.

Either way the credits are never counted, and the database is not touched.

## Also open, not yet asked

«Ф. Вальца» (machinery, the first Moscow «Робертъ и Бертрамъ», quoted 1905-06 p. 228) shares a surname with К. Ѳ. Вальцъ
but prints a different initial. It was left out of option B; it should be put to RG separately.

## Files here

- `designer_explorer_draft.html`: option B's page. To view it, copy it beside `designers.json` built with the patch
  (it fetches `designers.json` from its own folder).
- `export_designer_data.same_surname.patch`: option B's change to `../export_designer_data.py` (SAME_SURNAME map; the
  credits go to `surname_rows` on the person instead of separate entries). Apply with `git apply`, re-run the export.

## To resume

Ask RG which display she wants (A or B), one question with the Шеньянъ example. If B: apply the patch, move the draft over
`../designer_explorer.html`, re-export, check all pop-ups, update the artifact, commit. Then ask about «Ф. Вальца».
