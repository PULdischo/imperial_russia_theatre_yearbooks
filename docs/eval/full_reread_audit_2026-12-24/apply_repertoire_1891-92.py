"""Full re-read audit, Repertoire 1891-92: every item of groups 1-5 that needs no ruling (findings.md, "Repertoire 1891-92").

RG 2026-12-25: "Do all Group 1-5 items that don't require my input and ask me about what does." Two blind readers agreed
against the stored text in every cell below, and Claude zoomed each one on the scan
(outputs/full_reread_audit_2026-12-24/repertoire/images; finding aid, not RG's reading; evidence_rep_1891-92_group1_titles.png).
Every value changes to the printed form; damaged type keeps the intended letter (29 Dec «Ку[з]минишна»); the misprint
«avee» is kept as printed (RG 2026-12-24: raw keeps misprints) and keeps its work through work_title_aliases.csv.
Row order and event ids are unchanged (on every 1891-92 page event id = raw position, checked 2026-12-25); the one added
work goes at the END of its own cell's works list. Every edit asserts the stored value first, so a re-run reports
"already" instead of editing twice.

NOT edited here (RG's input needed): 19 Apr «Les Ou riers» (how to store a dropped letter); the 13-16 Feb pupils' band
(scope); whether «масляница» and «масленица» are one work; the 28 Dec / 4 Jan dash halves. Held for the volume: the dot
over the е of 16 Oct «Мелентьева» (stored without it).

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1891-92.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-25 (two blind readers + scan zoom)"
P = "repertoire_1891-92_"

# Group 4. page, 1-based positions (every session of the date row), stored date_text, printed date_text
DATES = [
    ("p003", [31, 32, 33, 34, 35], "8 Воскресъ.", "8 Воскрес."),
    ("p003", [41, 42, 43, 44, 45], "10 Вторникъ.", "10 Вторникъ"),                  # no stop: cell full
    ("pair002", [1, 12, 22, 32, 42], "16 Августа. Пятн.", "16 Пятн."),               # month from the running head
    ("pair004", [31, 32, 33, 34, 35], "3 Четверг.", "3 Четвергъ."),
    ("pair008", [19, 20, 85, 86, 91, 92, 97, 98, 106, 107], "14 Четверг.", "14 Четвергъ."),
    ("pair010", [7, 8, 9, 10, 11, 95], "17 Ноября. Воскрес.", "17 Воскрес."),        # month from the running head
    ("pair010", [29, 30, 31, 32, 99], "21 Четверг.", "21 Четвергъ."),
    ("pair010", [59, 60, 62, 63], "28 Четверг.", "28 Четвергъ."),                    # the 5th session already printed form
    ("pair014", [1, 2, 3, 4, 5, 6, 7], "30 Декабря. Понед.", "30 Понед."),           # month from the running head
    ("pair016", [42, 43, 44, 45, 46], "30 Четвергъ.", "30 Четвергъ"),
    ("pair018", [123, 124, 125, 126, 127], "8 Воскр.", "8 Воскрес."),
    ("pair020", [6, 7, 8, 9, 10], "10 Вторникъ.", "10 Вторникъ"),
    ("pair020", [41, 42, 43, 44, 45], "17 Вторникъ.", "17 Вторникъ"),
    ("pair020", [66, 67, 68, 69, 70], "22 Воскресенье.", "22 Воскрес."),
    ("pair020", [76, 77, 78, 79, 80], "24 Вторникъ.", "24 Вторникъ"),
    ("pair022", [23], "15 апрѣля. Среда.", "15 Среда."),                              # month from the running head; 4 already
    ("pair022", [43, 44, 45, 46, 55], "7 Апрѣля. Вторникъ.", "7 Вторникъ."),         # month from the running head
    ("pair024", [31, 32, 33, 34, 35], "3 Воскресенье", "3 Воскрес."),
]

# Groups 1-3. page, position, title of the work (as stored), field, stored value, printed value
WORKS = [
    ("pair006", 79, "Шато-нѣмъ", "work_title", "Шато-нѣмъ", "Шато-икемъ"),                              # 8 Oct Малый
    ("pair006", 93, "Шато-нѣмъ", "work_title", "Шато-нѣмъ", "Шато-икемъ"),                              # 22 Oct Малый
    ("pair016", 21, "Эскларманда", "work_title", "Эскларманда", "Эсклармонда"),                         # 26 Jan Мар.
    ("pair016", 47, "Эскларманда", "work_title", "Эскларманда", "Эсклармонда"),                         # 31 Jan
    ("pair016", 78, "Эскларманда", "work_title", "Эскларманда", "Эсклармонда"),                         # 6 Feb
    ("pair016", 94, "Эскларманда", "work_title", "Эскларманда", "Эсклармонда"),                         # 9 Feb веч.
    ("pair008", 34, "Замшевыя люди", "work_title", "Замшевыя люди", "Замшевые люди"),                   # 28 Oct Мих.
    ("pair008", 50, "Замшевыя люди", "work_title", "Замшевыя люди", "Замшевые люди"),                   # 30 Oct
    ("pair008", 60, "Замшевыя люди", "work_title", "Замшевыя люди", "Замшевые люди"),                   # 4 Nov
    ("pair012", 68, "Гамлетъ Сидоровичъ и Офеля Кузьминишна", "work_title",
     "Гамлетъ Сидоровичъ и Офеля Кузьминишна", "Гамлетъ Сидоровичъ и Офелія Кузминишна"),               # 29 Dec Алекс. веч.
    ("pair004", 36, "Не все коту масленица", "work_title", "Не все коту масленица", "Не все коту масляница"),  # 30 Sep Алекс.
    ("pair004", 41, "Не все коту масленица", "work_title", "Не все коту масленица", "Не все коту масляница"),  # 4 Oct
    ("pair004", 56, "Не все коту масленица", "work_title", "Не все коту масленица", "Не все коту масляница"),  # 7 Oct
    ("pair006", 26, "Василиса Мѣлентьева", "work_title", "Василиса Мѣлентьева", "Василиса Мелентьева"),  # 16 Oct Алекс.
    ("pair010", 89, "Уголок Москвы", "work_title", "Уголок Москвы", "Уголокъ Москвы"),                  # 6 Dec Алекс.
    ("pair010", 9, "Евгений Онѣгинъ", "work_title", "Евгений Онѣгинъ", "Евгеній Онѣгинъ"),              # 17 Nov Большой
    ("pair012", 102, "Случайно случившийся случай", "work_title",
     "Случайно случившийся случай", "Случайно случившійся случай"),                                     # 26 Dec Малый
    ("pair024", 12, "Фотографъ любитель", "work_title", "Фотографъ любитель", "Фотографъ-любитель"),    # 27 Apr Алекс.
    ("pair012", 82, "Виндзорскія проказницы", "genre", None, "ком."),                                   # 9 Dec Малый
    ("pair012", 18, "Семь бѣдъ—одинъ отвѣтъ", "genre", None, "ком."),                                   # 13 Dec Малый
    ("pair012", 39, "Заварила кашу—расхлебывай", "genre", None, "фарсъ."),                              # 17 Dec Малый
    ("pair004", 98, "По кровавымъ слѣдамъ", "genre", "фарс.", "фарсъ."),                                # 26 Sep Малый
    ("pair018", 27, "По кровавымъ слѣдамъ", "genre", "фарс.", "фарсъ."),                                # 13 Feb Малый веч.
    ("pair018", 37, "Заварила кашу—расхлебывай", "genre", "фарс.", "фарсъ."),                           # 14 Feb Малый веч.
    ("pair016", 39, "Въ такую ночь!..", "work_title", "Въ такую ночь!..", "Въ такую ночь!..."),         # 29 Jan Мих.
    ("pair016", 69, "Въ такую ночь!..", "work_title", "Въ такую ночь!..", "Въ такую ночь!..."),         # 4 Feb Алекс.
    ("pair018", 51, "Лѣтнія грезы", "genre", "ком.", "ком"),                                            # 16 Feb Алекс. веч.
    ("pair020", 57, "Die Ehre", "genre", "Schausp.", "Schausp,"),                                       # 20 Mar Алекс.
    ("pair018", 80, "On ne badine pas avec l'amour", "work_title",
     "On ne badine pas avec l'amour", "On ne badine pas avee l'amour"),                                 # 27 Feb Мих.: misprint
]

# Group 1: the missing third work of 23 Oct Александринскій (appended at the end of that cell's works list).
APPEND = [("pair006", 55, ["Ваалъ", "Бѣда отъ нѣжнаго сердца"], {"work_title": "Фотографъ-любитель", "genre": "ш."})]
# Cell-level fields. page, position, field, stored, printed
CELL = [
    ("pair020", 98, "annotation", "Bénéfice de M-lle Balietta.", "Bénéfice de M-lle Balletta."),       # 6 Apr Мих.
    ("pair004", 2, "session", "morning", "unspecified"),                                               # 1 Oct Алекс.: no label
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
    assert len(hits) == 1, (pg, i, [(w["work_title"], w.get("genre")) for w in s["works"]])
    hits[0][field] = new
    what = "title" if field == "work_title" else f"genre of «{title}»"
    note(s, f"{what} «{old}» -> «{new}»"); n += 1
    print(pg, i, s["date_text"], s["theater"], what, f"«{old}» -> «{new}»")

for pg, i, before, work in APPEND:
    s = sess(pg)[i - 1]; titles = [w["work_title"] for w in s["works"]]
    if titles == before + [work["work_title"]]: already += 1; print("already", pg, i, "append"); continue
    assert titles == before, (pg, i, titles)
    s["works"].append(dict(work)); note(s, f"added missing work «{work['work_title']}, {work['genre']}»"); n += 1
    print(pg, i, s["date_text"], s["theater"], "added", work["work_title"])

for pg, i, field, old, new in CELL:
    s = sess(pg)[i - 1]
    if s.get(field) == new: already += 1; print("already", pg, i, field); continue
    assert s.get(field) == old, (pg, i, field, s.get(field))
    s[field] = new; note(s, f"{field} «{old}» -> «{new}»"); n += 1
    print(pg, i, s["date_text"], s["theater"], field, f"«{old}» -> «{new}»")

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
