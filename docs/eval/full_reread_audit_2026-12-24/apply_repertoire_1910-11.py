"""Full re-read audit, Repertoire 1910-11: no-ruling edits (findings.md, "Repertoire 1910-11").

Two blind readers on all 56 table pages (p001-p056 = printed pp. 2-57; embedded scan images about 2,450-2,580 px wide,
extracted from the PDF; PDF page 0 is the section title page). The readers and the database disagree on 109 cells
(p056, the printed p. 57 of dashes excluded from research, and the already-ruled «9 Четвергъ.» row left out); every
one was checked on the scan by four checkers (outputs/full_reread_audit_2026-12-24/repertoire/check/checked_1011.csv)
and the receipts, letter-level and low/medium-confidence cells zoomed again by Claude. The presence-row sweep found one
database cell the readers paired differently (17 Apr Большой, held for RG); the scope-prefix sweep found two act lines
split between title and note (30 Sep Большой, 16 Apr Маріинскій) and five numbered bills.
Every edit follows a standing ruling: misprints kept verbatim (work_title_aliases.csv joins them); genre stops and
commas as the ink shows them; stops after bare titles / scope lines held; scope (act) lines stay in the title and carry
no genre; receipts as printed; apostrophe glyphs cosmetic. Numbered programmes (28 Nov Маріинскій, 30 Dec Большой,
29 Jan Маріинскій, 12 Apr Малый): RG 2026-12-31 "drop the numbers but store them in the notes" -- titles without the
numbers, the numbered bill verbatim in the note (one item per line, after the banner). 12 Apr Малый: the three act
lines had been given genres that are not printed (траг., др., ком.): removed.
Held: 13 Feb Маріинскій «1)-е 1 д. бал. «Донъ-Кихотъ»» and 17 Apr Большой (both cells printed «УТРО.») for RG;
11 Nov Малый «1542 р, 59 к.» stays (readers and a checker read a stop; Claude's zoom shows a narrow tailed mark, as the
2026-10-27 check read it; receipts_print_typos keeps 1542.59 either way).
"""

import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-31 (two blind readers + scan zoom)"
P = "repertoire_1910-11_"

DATES = []
WORKS = [
    ('p014', 13, 'Amor—omnia (Любовь—все)', 'work_title', 'Amor—omnia (Любовь—все)', 'Amor—-omnia (Любовь—все)'),
    ('p026', 16, 'Amor—omnia (Любовь—все)', 'work_title', 'Amor—omnia (Любовь—все)', 'Amor--omnia (Любовь—все)'),
    ('p032', 7, 'Садко', 'genre', 'опера-былина', 'опера-былина.'),
    ('p032', 14, 'Дмитрій Самозванецъ и Василій Шуйскій', 'genre', 'драмат. хроника', 'драмат. хроника.'),
    ('p035', 10, '1)-е 1 д. бал. «Донъ-Кихотъ»', 'work_title', '1)-е 1 д. бал. «Донъ-Кихотъ»', '-е 1 д. бал. «Донъ-Кихотъ»'),
    ('p037', 26, 'Le voleur', 'genre', 'com.', 'com,'),
    ('p050', 7, 'Аленький цвѣточекъ', 'work_title', 'Аленький цвѣточекъ', 'Аленькій цвѣточекъ'),
    ('p050', 11, 'Сцена 3-го д. траг. Марія Стюартъ', 'genre', 'траг.', None),
    ('p050', 11, '3-е и 4-е д. драмы Старый закалъ', 'genre', 'др.', None),
    ('p050', 11, '3-е д. ком. Волки и овцы', 'genre', 'ком.', None),
    ('p051', 19, 'Трагедія о Гамлетѣ, принцѣ Датскомъ.', 'work_title', 'Трагедія о Гамлетѣ, принцѣ Датскомъ.', 'Трагедія о Гамяетѣ, принцѣ Датскомъ.'),
]
CELL = [
    ('p008', 3, 'annotation', '1, 2, 3 и 4 д.', None),
    ('p049', 5, 'annotation', '1, 2, 3 и 4 д.', None),
    ('p008', 8, 'receipts_text', '3977 р. 50 к', '3977 р. 50 к.'),
    ('p012', 5, 'receipts_text', '3977 р. 50 к.', '3977 р 50 к.'),
    ('p050', 7, 'session', 'evening', 'morning'),
    ('p009', 10, 'annotation', 'Спектакль по уменьшеннымъ цѣнамъ', 'Спентакль по уменьшеннымъ цѣнамъ'),
    ('p035', 10, 'annotation', 'Юбилейный спектакль за 20-ти-лѣтнюю службу М. Ф. Кшесинской.', 'Юбилейный спектакль за 20-ти-лѣтнюю службу М. Ф. Кшесинской.\n1)-е 1 д. бал. «Донъ-Кихотъ»,\n2) 3-е д. бал. «Пахита»,\n3) 3-е д. бал. «Фіаметта».'),
    ('p038', 20, 'annotation', 'Въ день 50-ти-лѣтія освобожденія крестьянъ.', 'Въ день 50-ти-лѣтія освожденія крестьянъ.'),
    ('p019', 4, 'annotation', 'Бенефисъ кордебалета.', 'Бенефисъ кордебалета.\n1) Капризы бабочки, бал.\n2) Арлекинада, бал.\n3) Дивертиссементъ.'),
    ('p026', 11, 'annotation', 'Въ пользу Сергіево-Елисаветинскаго Трудового Убѣжища.', 'Въ пользу Сергіево-Елисаветинскаго Трудового Убѣжища.\n1) Риголетто, оп.\n2) Балетный дивертиссментъ.'),
    ('p033', 1, 'annotation', 'На усиленіе средствъ состоящаго подъ Высочайшимъ предсѣдательствомъ Государыни Императрицы Александры Ѳеодоровны комитета для сбора пожертвованій въ пользу пострадавшихъ отъ землетрясенія въ Семирѣченской Области.', 'На усиленіе средствъ состоящаго подъ Высочайшимъ предсѣдательствомъ Государыни Императрицы Александры Ѳеодоровны комитета для сбора пожертвованій въ пользу пострадавшихъ отъ землетрясенія въ Семирѣченской Области.\n1) Увертюра изъ оп. «Динора».\n2) 4 д. оп. «Гугеноты».\n3) 2-я карт. 2-го д. оп. «Евгеній Онѣгинъ».\n4) 2 д. оп. «Лакмэ».\n5) Прологъ изъ оп. «Паяцы».\n6) д. оп. «Ромео и Джульетта».'),
    ('p050', 11, 'annotation', 'Въ пользу Иверской Общины сестеръ милосердія Краснаго Креста, находящейся подъ покровительствомъ Ея Императорскаго Высочества Великой Княгини Елизаветы Ѳеодоровны.', 'Въ пользу Иверской Общины сестеръ милосердія Краснаго Креста, находящейся подъ покровительствомъ Ея Императорскаго Высочества Великой Княгини Елизаветы Ѳеодоровны.\n1) Сцена 3-го д. траг. Марія Стюартъ.\n2) 3-е и 4-е д. драмы Старый закалъ.\n3) 3-е д. ком. Волки и овцы.'),
]
SPLIT = [
    ('p008', 3, '«Гугеноты»', 'оп.', '1, 2, 3 и 4 д. оп. «Гугеноты».', None),
    ('p049', 5, '«Гугеноты»', 'оп.', '1, 2, 3 и 4 д. оп. «Гугеноты».', None),
]
APPEND = []
DASH = []
SWAP = []
REMOVE = []
INSERT = []
THEATER = []
RG_NOTES = [
    ('p050', 7, 'RG 2026-12-31: second half of a split cell, printed «УТРО.» like the first half; stored as printed, evening in the research layer (RESEARCH_TIME_OF_DAY_OVERRIDES)'),
    ('p019', 4, 'RG 2026-12-31: printed items numbered 1), 2) ...; titles stored without the numbers, the numbered bill kept verbatim in the note ("drop the numbers but store them in the notes")'),
    ('p026', 11, 'RG 2026-12-31: printed items numbered 1), 2) ...; titles stored without the numbers, the numbered bill kept verbatim in the note ("drop the numbers but store them in the notes")'),
    ('p033', 1, 'RG 2026-12-31: printed items numbered 1), 2) ...; titles stored without the numbers, the numbered bill kept verbatim in the note ("drop the numbers but store them in the notes")'),
    ('p035', 10, 'RG 2026-12-31: printed items numbered 1), 2) ...; titles stored without the numbers, the numbered bill kept verbatim in the note ("drop the numbers but store them in the notes"); first item printed «1)-е 1 д.», only «1)» dropped (RG 2026-12-31: "Drop just «1)»")'),
    ('p050', 11, 'RG 2026-12-31: printed items numbered 1), 2) ...; titles stored without the numbers, the numbered bill kept verbatim in the note ("drop the numbers but store them in the notes")'),
]

def load(pg):
    p = RAW / f"{P}{pg}.raw.json"; t = p.read_text(encoding="utf-8"); d = json.loads(t)
    for ind in (2, 4, 1, None):
        for ea in (False, True):
            for tr in ("", "\n"):
                if json.dumps(d, indent=ind, ensure_ascii=ea) + tr == t:
                    return p, d, (ind, ea, tr)
    raise SystemExit(f"format not recognised: {p}")


pages, n, already = {}, 0, 0
def sess(pg):
    if pg not in pages: pages[pg] = load(pg)
    return pages[pg][1]["sessions"]
def note(s, what):
    s["_fix_note"] = (s["_fix_note"] + "; " if s.get("_fix_note") else "") + f"{TAG}: {what} (as printed)"

for pg, idx, old, new in DATES:
    S = sess(pg)
    assert [i for i, s in enumerate(S, 1) if s.get("date_text") == old] in (idx, []), (pg, old)
    for i in idx:
        s = S[i - 1]
        if s["date_text"] == new: already += 1; continue
        assert s["date_text"] == old, (pg, i, s["date_text"])
        s["date_text"] = new; note(s, f"date «{old}» -> «{new}»"); n += 1
    print(pg, idx, f"«{old}» -> «{new}»")

for pg, i, title, field, old, new in WORKS:
    s = sess(pg)[i - 1]
    cur_title = new if field == "work_title" else title
    if len([w for w in s["works"] if w["work_title"] == cur_title and w.get(field) == new]) == 1:
        already += 1; print("already", pg, i, field, new); continue
    hits = [w for w in s["works"] if w["work_title"] == title and w.get(field) == old]
    assert len(hits) == 1, (pg, i, title, [(w["work_title"], w.get("genre")) for w in s["works"]])
    hits[0][field] = new
    what = "title" if field == "work_title" else f"genre of «{title}»"
    note(s, f"{what} «{old}» -> «{new}»"); n += 1
    print(pg, i, s["date_text"], s["theater"], what, f"«{old}» -> «{new}»")

for pg, i, old, old_genre, new_title, new_genre in SPLIT:
    s = sess(pg)[i - 1]
    if [w for w in s["works"] if w["work_title"] == new_title and w.get("genre") == new_genre]:
        already += 1; print("already split", pg, i); continue
    hits = [w for w in s["works"] if w["work_title"] == old and w.get("genre") == old_genre]
    assert len(hits) == 1, (pg, i, old, [(w["work_title"], w.get("genre")) for w in s["works"]])
    hits[0]["work_title"], hits[0]["genre"] = new_title, new_genre
    note(s, f"«{old}» split into title «{new_title}» and genre «{new_genre}»"); n += 1
    print(pg, i, s["date_text"], s["theater"], "split", new_title, "|", new_genre)

for pg, i, title in REMOVE:
    s = sess(pg)[i - 1]; titles = [w["work_title"] for w in s["works"]]
    if title not in titles: already += 1; print("already", pg, i, "remove", title); continue
    assert titles[-1] == title and titles.count(title) == 1, (pg, i, titles)
    s["works"].pop(); note(s, f"line «{title}» merged into the item above it"); n += 1
    print(pg, i, s["date_text"], s["theater"], "merged", title)

for pg, i, before, work in APPEND:
    s = sess(pg)[i - 1]; titles = [w["work_title"] for w in s["works"]]
    if titles == before + [work["work_title"]]: already += 1; print("already", pg, i, "append"); continue
    assert titles == before, (pg, i, titles)
    s["works"].append(dict(work))
    note(s, f"added missing work «{work['work_title']}{', ' + work['genre'] if work['genre'] else ''}» (appended)"); n += 1
    print(pg, i, s["date_text"], s["theater"], "added", work["work_title"])

for pg, i, at, after, work in INSERT:
    s = sess(pg)[i - 1]; titles = [w["work_title"] for w in s["works"]]
    if titles == after[:at] + [work["work_title"]] + after[at:]: already += 1; print("already", pg, i, "insert"); continue
    assert titles == after, (pg, i, titles)
    s["works"].insert(at, dict(work))
    note(s, f"added missing work «{work['work_title']}{', ' + work['genre'] if work['genre'] else ''}» (printed position {at + 1})"); n += 1
    print(pg, i, s["date_text"], s["theater"], "inserted", work["work_title"], "at", at + 1)

for pg, i, field, old, new in CELL:
    s = sess(pg)[i - 1]
    if s.get(field) == new: already += 1; print("already", pg, i, field); continue
    assert s.get(field) == old, (pg, i, field, s.get(field))
    s[field] = new; note(s, f"{field} «{old}» -> «{new}»"); n += 1
    print(pg, i, s["date_text"], s["theater"], field, f"«{old}» -> «{new}»")

for pg, i, text in RG_NOTES:
    s = sess(pg)[i - 1]
    if text in (s.get("_fix_note") or ""): already += 1; print("already", pg, i, "RG note"); continue
    s["_fix_note"] = (s["_fix_note"] + "; " if s.get("_fix_note") else "") + text; n += 1
    print(pg, i, s["date_text"], s["theater"], "RG note:", text)

for pg, old, new in THEATER:
    for s in sess(pg):
        if s["theater"] == old: s["theater"] = new; note(s, f"theatre «{old}» -> «{new}»"); n += 1
    print(pg, "theatre", old, "->", new)

for pg, a, b, a_titles, b_titles in SWAP:
    S = sess(pg); x, y = S[a - 1], S[b - 1]
    if [w["work_title"] for w in x["works"]] == b_titles and [w["work_title"] for w in y["works"]] == a_titles:
        already += 1; print("already swapped", pg, a, b); continue
    assert [w["work_title"] for w in x["works"]] == a_titles and [w["work_title"] for w in y["works"]] == b_titles, (pg, a, b)
    assert x["session"] == "morning" and y["session"] == "evening" and x["date_text"] == y["date_text"]
    for k in ("works", "receipts_text"): x[k], y[k] = y[k], x[k]
    note(x, "bill and receipts swapped with the evening cell"); note(y, "bill and receipts swapped with the morning cell"); n += 2
    print(pg, a, b, x["date_text"], x["theater"], "morning/evening swapped")

for pg, th, dt, ses in DASH:
    S = sess(pg)
    row = [s for s in S if s["date_text"] == dt]
    have = [s for s in row if s["theater"] == th and s["session"] == ses]
    if have:
        assert len(have) == 1 and have[0]["is_dark"] and not have[0]["works"], (pg, th, dt)
        already += 1; print("already", pg, th, dt, ses); continue
    assert row and not [s for s in row if s["theater"] == th and s["session"] in (ses, "unspecified")], (pg, th, dt)
    S.append({"date_text": dt, "month_text": row[0]["month_text"], "year_text": row[0]["year_text"], "session": ses, "theater": th,
              "is_dark": True, "receipts_text": None, "annotation": None, "works": [],
              "_source": f"{TAG}: printed dash cell the stored page lacked (appended at the end; ids unchanged)",
              "_fix_note": f"{TAG}; RG 2026-12-29: closed sessions recorded verbatim"})
    n += 1; print(pg, dt, th, ses, "dash cell appended as position", len(S))

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
