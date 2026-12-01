#!/usr/bin/env python3
"""Draft the structural caption fixes: text in the wrong block, read against the scan.

Evidence for each page: structural_check.csv (a reader at full resolution, not blind), the
first blind reading (readings/), and for the word fixes the second blind reading. Every
change is a page-scoped find/replace for apply_review_text_corrections.py. A move is two
rules on the same page, deleting first and inserting second, so each find string occurs
exactly once at the moment its rule runs.

Kinds
  dup      words repeated by the extraction («Мравина—въ Мравина—въ Мравина—въ»)
  to_body  review text stored as a caption: moved into the body block it continues
  to_cap   a caption line stored in the body or as a heading: moved into the caption
  add      a printed caption line production dropped
  drop     text stored as a caption that is not one (an engraver's or artist's signature,
           lettering drawn in a plate, a caption seen through a tissue guard, a caption of
           the facing leaf)

Not drafted (need more than a move; listed in the README): 1892-93 MSK ballet p009 (the body
itself is missing printed lines), 1890-91 SP all p027 (the fold-out legend, stored as heading
and list items with misreads, needs a second reading), 1893-94 SP ballet p009 (its running
text has no body block to go to), 1899-00 SP ballet p011 (plate lettering stored as a heading).

Writes proposed_corrections_3.csv.
"""
from __future__ import annotations
import csv
from pathlib import Path

HERE = Path(__file__).parent

SR = "structural_check.csv"
R = [
    # ---- dup
    ("dup", "review_1894-95_MSK_ballet_p006",
     "«Бретонскій танецъ»—г-жа танецъ»—г-жа танецъ»—г-жа Чернявская", "«Бретонскій танецъ»—г-жа Чернявская"),
    ("dup", "review_1894-95_SP_ballet_p007",
     "г-жа Трефилова—въ Трефилова—въ Трефилова—въ роляхъ Флоры и Купидона («Пробужденіе Флоры»), балетъ",
     "г-жа Трефилова—въ роляхъ Флоры и Купидона\n(«Пробужденіе Флоры», балетъ"),
    ("dup", "review_1894-95_SP_opera_p022",
     "Г-жа Мравина—въ Мравина—въ Мравина—въ роли Розины", "Г-жа Мравина—въ роли Розины"),
    ("dup", "review_1903-04_MSK_ballet_p002",
     "«Золотая рыбка», балетъ.Актъ\nбалетъ.Актъ I, картина 1-я.Рыбакъ\n1-я.Рыбакъ и старуха",
     "«Золотая рыбка», балетъ.\nАктъ I, картина 1-я.\nРыбакъ и старуха"),
    ("dup", "review_1896-97_SP_ballet_p012", "балетъ М.И. М.И. Петипа).", "балетъ М. И. Петипа)."),
    # ---- to_body
    ("to_body", "review_1890-91_MSK_ballet_p004",
     "«Фликъ, твоей супру-\nгою будетъ та дѣву-\nшка, которая владѣетъ\nдругою половиною это-\nго якоря». Оба друга\nпринуждены подчиниться\nсудьбѣ и возвращаются на\nземлю.", ""),
    ("to_body", "review_1890-91_MSK_ballet_p004", "Второй актъ изображаетъ бурное",
     "«Фликъ, твоей супру-\nгою будетъ та дѣву-\nшка, которая владѣетъ\nдругою половиною это-\nго якоря». Оба друга\nпринуждены подчиниться\nсудьбѣ и возвращаются на\nземлю.\nВторой актъ изображаетъ бурное"),
]
P071 = ("бандисты и тре-\nбуютъ вина;\nМаріетта и ея\nподруги при-\nносятъ вино.\nКалькабрино по-\nраженъ красотой Ма-\n"
        "ріетты; она, напро-\nтивъ, испытываетъ чувство\nстраха и отвращенія къ кон-\nтрабандисту. Товарищи послѣдняго\n"
        "ухаживаютъ за подругами Маріетты.\nСигала ревнуетъ. Калькабрино своимъ\nбогатствомъ и повелительнымъ тономъ\n"
        "внушаетъ такой страхъ и уваженіе Рене, что\nонъ не въ силахъ отказать контрабандисту въ\nпозволеніи потанцовать съ молодыми дѣвуш-")
P012 = ("воспитанники Импера-\nторскаго С.-Петербург-\nскаго театральнаго учи-\nлища). Затѣмъ, слѣдуетъ\nсостязаніе въ танцахъ, на")
P015_OLD = ("Кякштъ, воспитанницы\nПетипа 1-я, Сѣдова, Бѣ-\nлинская, Егорова, Андрі-\nянова, Групильонъ, вос-\nпитанницы Обуховъ,\n"
            "Осиповъ, Оокинъ, Ог-\nневъ, Барышистовъ, Ива-\nновъ).")
P015_NEW = P015_OLD.replace("вос-\nпитанницы Обуховъ", "вос-\nпитанники Обуховъ").replace("Оокинъ", "Ѳокинъ")
LEGAT = "Г. Легатъ 1-й—въ роли\nБеранже\n(«Раймонда», балетъ\nЛ. Пашковой и\nМ. И. Петипа)."
P018_TAIL = "мень и по\nбокамъ его\nдва идола; вда-\nли — Долинское\nозеро и на немъ озер-\nной городъ. Вечеръ."
ZV = "(«Звѣзды», балетъ К. Ѳ. Вальца и И. Н. Хлюстина)."
R += [
    ("to_body", "review_1890-91_SP_all_p071", P071, ""),
    ("to_body", "review_1890-91_SP_all_p071", "Агалія\nи прочіе контра-", "Агалія\nи прочіе контра-\n" + P071),
    ("to_body", "review_1896-97_SP_ballet_p012", P012, ""),
    ("to_body", "review_1896-97_SP_ballet_p012", "(La Bourrée—воспитанницы и", "(La Bourrée—воспитанницы и\n" + P012),
    ("to_cap", "review_1897-98_SP_ballet_p015", "забавамъ; " + LEGAT, "забавамъ;"),
    ("to_body", "review_1897-98_SP_ballet_p015", P015_OLD, LEGAT),
    ("to_body", "review_1897-98_SP_ballet_p015", "гг. Легатъ 1-й,", "гг. Легатъ 1-й,\n" + P015_NEW),
    ("to_body", "review_1892-93_SP_opera_p018", "Римскаго-Корсакова)." + P018_TAIL, "Римскаго-Корсакова)."),
    ("to_body", "review_1892-93_SP_opera_p018", "дѣнъ Бужъ-Ка-", "дѣнъ Бужъ-Ка-\n" + P018_TAIL),
    # ---- to_cap
    ("to_cap", "review_1894-95_MSK_opera_p000", "«Донъ Жуанъ». («Донъ Жуанъ», опера В. Моцарта).", "«Донъ Жуанъ»."),
    ("to_cap", "review_1894-95_MSK_opera_p000", "Г-жа Дейша-Сіоницкая—въ роли\nДонны Анны",
     "Г-жа Дейша-Сіоницкая—въ роли\nДонны Анны\n(«Донъ Жуанъ», опера В. Моцарта)."),
    ("to_cap", "review_1894-95_SP_ballet_p003", "Трефилова, («Тщетная предосторожность», балетъ Доберваля).", "Трефилова,"),
    ("to_cap", "review_1894-95_SP_ballet_p003", "въ роляхъ\nНикеза и Мишо",
     "въ роляхъ\nНикеза и Мишо\n(«Тщетная предосторожность», балетъ Доберваля)."),
    ("to_cap", "review_1896-97_SP_ballet_p005", "верховный жрецъ («Млада», балетъ М. И. Петипа).\nРадегаста",
     "верховный жрецъ\nРадегаста"),
    ("to_cap", "review_1896-97_SP_ballet_p005", "«Литовскій танецъ»\nГ-жа Гельцеръ и г. Лукьяновъ",
     "«Литовскій танецъ»\nГ-жа Гельцеръ и г. Лукьяновъ\n(«Млада», балетъ М. И. Петипа)."),
    ("to_cap", "review_1897-98_MSK_ballet_p013", "«Sérénade»", ""),
    ("to_cap", "review_1897-98_MSK_ballet_p013", ZV, ""),
    ("to_cap", "review_1897-98_MSK_ballet_p013", "Восп-ца Гостемирова.                   Восп-ца Бурина.",
     "Восп-ца Гостемирова.                   Восп-ца Бурина.\n«Sérénade»\n" + ZV),
    ("to_cap", "review_1897-98_MSK_ballet_p003", "«Менуэтъ»", ""),
    ("to_cap", "review_1897-98_MSK_ballet_p003", ZV, ""),
    ("to_cap", "review_1897-98_MSK_ballet_p003", "Г. Кувакинъ. Г. Ермолаевъ.",
     "Г. Кувакинъ. Г. Ермолаевъ.\n«Менуэтъ»\n" + ZV),
    ("to_cap", "review_1897-98_MSK_ballet_p004", "«Группа охотниковъ»", ""),
    ("to_cap", "review_1897-98_MSK_ballet_p004", "(«Звѣзды»*, балетъ К. Ѳ. Вальца и И. Н. Хлюстина).", ""),
    ("to_cap", "review_1897-98_MSK_ballet_p004", "Г-жа Никитина 2-я. Восп-ца Токарева.",
     "Г-жа Никитина 2-я. Восп-ца Токарева.\n«Группа охотниковъ»\n(«Звѣзды»*, балетъ К. Ѳ. Вальца и И. Н. Хлюстина)."),
    ("to_cap", "review_1892-93_SP_opera_p040", "гер- Г. Яковлевъ—въ роли Роберта, герцога Бургундскаго Хакіа", "гер- Хакіа"),
    ("to_cap", "review_1892-93_SP_opera_p040", "(«Іоланта», опера П. И. Чайковскаго).",
     "Г. Яковлевъ—въ роли Роберта, герцога Бургундскаго\n(«Іоланта», опера П. И. Чайковскаго)."),
    # ---- add
    ("add", "review_1895-96_SP_ballet_p015", "20) Самоѣды.", "20) Самоѣды.\n(«Конекъ-горбунокъ», балетъ Сенъ-Леона)."),
    # ---- drop
    ("drop", "review_1907-08_MSK_ballet_p007", "Рис. М. Сескинъ", ""),
    ("drop", "review_1907-08_SP_ballet_p000", "А. Лев.", ""),
    ("drop", "review_1899-00_SP_ballet_p011", "К. Сомовъ.", ""),
    ("drop", "review_1899-00_SP_ballet_p021", "Théâtre de l’Hermitage Л. Бакстъ.", "Л. Бакстъ."),
    ("drop", "review_1899-00_SP_ballet_p022", "Théâtre de l’Hermitage.", ""),
    ("drop", "review_1907-08_SP_ballet_p005",
     "Г. Нижинскій—первый танцовщикъ Петербургскаго балета.Съ парижской фотографіи Гершеля.", ""),
    ("drop", "review_1893-94_SP_ballet_p008", "Московское посольство.\nРисунокъ художника Ф. С. Корвинскаго.", ""),
]

WHY = {
    "dup": "words repeated by the extraction; the caption is printed once",
    "to_body": "review text that production stored as a caption, moved into the body block it continues "
               "(or, 1897-98 SP p015, the figure's real caption moved out of the body)",
    "to_cap": "a printed caption line that production stored in the body or as a heading, moved into the caption",
    "add": "a printed caption line production dropped",
    "drop": "not caption text: an artist's or engraver's signature, lettering drawn in the plate, a caption seen "
            "through a tissue guard (printed on the next leaf), or a caption of the facing leaf",
}


def is_insert(find: str, repl: str, kind: str = "") -> bool:
    """Both halves of a move (and any insertion) become block field edits with exact before/after values.
    As find/replace rules they are not idempotent: an insertion keeps its find string in the replacement,
    and a deletion would, on a second run, find the moved text in its new block and delete it there."""
    return kind in ("to_body", "to_cap") or (bool(find) and find in repl)


def insert_edits() -> list[dict]:
    """The insertion halves of the moves as block field edits. Their old_value is the block as it stands
    when field edits run: production text with every round-2 find/replace rule applied (the applier runs
    text rules first, then block additions, then field edits)."""
    import pandas as pd
    csv.field_size_limit(10 ** 9)
    root = HERE.parents[2]
    blocks = list(csv.DictReader(open(root / "outputs/reviews/merged_full/review_block.csv", encoding="utf-8")))
    rules = [r for f in ("proposed_corrections_2.csv", "proposed_corrections_3.csv")
             for r in csv.DictReader(open(HERE / f, encoding="utf-8"))]   # 3 holds only the non-move rules
    for r in rules:
        for b in blocks:
            if b["page_id"].startswith(r["scope_page_prefix"]):
                for fld in ("text", "caption_text"):
                    if r["find"] in (b[fld] or ""):
                        b[fld] = b[fld].replace(r["find"], r["replace"])
    out = []
    for kind, pid, find, repl in R:
        if not is_insert(find, repl, kind):
            continue
        hits = [(b, fld) for b in blocks if b["page_id"] == pid for fld in ("text", "caption_text")
                if (b[fld] or "").count(find) == 1]
        assert len(hits) == 1, (pid, find[:40], len(hits))
        b, fld = hits[0]
        old = b[fld]
        b[fld] = old.replace(find, repl)
        out.append(dict(block_id=b["block_id"], field=fld, old_value=old, new_value=b[fld],
                        evidence=f"Captions audit 2026-11-30, structural ({kind}): {WHY[kind]}. Read against the "
                                 f"scan: {SR}, readings/ (blind). The insertion half of a move, as a field edit so it "
                                 "cannot apply twice."))
    return out


def main() -> None:
    with open(HERE / "proposed_corrections_3.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["find", "replace", "scope_page_prefix", "expected", "evidence"])
        w.writeheader()
        for kind, pid, find, repl in R:
            if is_insert(find, repl, kind):
                continue
            w.writerow(dict(find=find, replace=repl, scope_page_prefix=pid, expected=1,
                            evidence=f"Captions audit 2026-11-30, structural ({kind}): {WHY[kind]}. Read against the "
                                     f"scan: {SR}, readings/ (blind); crops outputs/reviews/caption_audit/crops/{pid}__*, "
                                     "work/structural/."))
    n = sum(not is_insert(f_, r_, k_) for k_, _, f_, r_ in R)
    print(n, "rules -> proposed_corrections_3.csv;", len(R) - n, "move halves go to the field edits (draft_deferred.py)")


if __name__ == "__main__":
    main()
