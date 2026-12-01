#!/usr/bin/env python3
"""Round 2: draft the confirmed caption errors that resolve.py could not draft automatically.

Two kinds, both from items where the two blind readings agree (resolved.csv verdict
production_wrong):

1. LAYOUT ONLY. Production glued a caption's lines together («Ярославна(«Князь Игорь»…»,
   «…).Рисунокъ»). Taken from the first reader's transcription ONLY when, with all whitespace
   removed, it is character-for-character identical to production: then nothing but line
   breaks and spaces change, and no word, letter or punctuation mark is touched.
2. BY HAND (MANUAL below): repeated or garbled spans, lines in the wrong order, a garbled
   honorific, and printed slips kept as printed. Every find string is production's exact
   text and must occur once on its page (body and captions), and every replacement is what
   both readings agree the print has.

Writes proposed_corrections_2.csv (format of review_text_corrections.csv). Nothing is applied.
"""
from __future__ import annotations
import csv
import re
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import compare as C  # noqa: E402

LAYOUT_ITEMS = ["S0010", "S0011", "S0014", "S0017", "S0087", "S0104", "S0105", "S0106", "S0107",
                "S0113", "S0118", "S0124", "S0150", "S0164"]

# (page_id, find, replace, items, note)
MANUAL = [
    ("review_1890-91_MSK_ballet_p003",
     "(«Приключенія Флика и Флока», балетъ Тальони и Мендеса, дѣйствіе 2-е, картина 4-я).Полводное царство, декорація К. Ѳ. Вальца",
     "Подводное царство, декорація К. Ѳ. Вальца\n(«Приключенія Флика и Флока», балетъ Тальони и Мендеса, дѣйствіе 2-е, картина 4-я).",
     "S0001, S0002", "the scene line is printed first; «Подводное»"),
    ("review_1891-92_SP_ballet_p007", "Сенъ-Жоржа и М. Петипа, дѣйствіе 4-е", "Сенъ-Жоржа и М. И. Петипа, дѣйствіе 4-е",
     "S0040", "the initials «М. И.» are printed"),
    ("review_1892-93_SP_ballet_p002", "Г-жа М. Петипа 1-я—въ роли Аспиччіи", "Г жа М. Петипа 1-я—въ роли Аспиччіи",
     "S0045", "printed without the hyphen (printer's slip, kept)"),
    ("review_1890-91_SP_all_p081", "пантомимы «L'Enfant prodigue».", "пантомимы «L Enfant prodigue».",
     "S0030", "printed without the apostrophe (kept); the body's «L'Enfant» is not touched"),
    ("review_1892-93_SP_ballet_p005", "Люсьень д’Эрвилли.", "Люсьенъ д’Эрвильи.", "S0046", ""),
    ("review_1893-94_SP_ballet_p008", "Рисунокъ профессора М. А. Шпикова.", "Рисунокъ профессора М. А. Шишкова.",
     "S0073", ""),
    ("review_1893-94_SP_opera_p028",
     "Г-жа Славина Г-жа Долина Г-жа Мравина Г-жа Михайлова\n(Кунили). (Мэгъ Поджъ). (Алиса Фордъ). (Наннетта).",
     "Г-жа Славина\n(Куикли).\nГ-жа Долина\n(Мэгъ Пэджъ).\nГ-жа Мравина\n(Алиса Фордъ).\nГ-жа Михайлова\n(Наннетта).",
     "S0089, S0090, S0091", "each name above its role, as printed under the four photographs; «Куикли», «Пэджъ»"),
    ("review_1894-95_SP_opera_p009",
     "художника П. Б. Ламбина(«Дубровскій»,\nЛамбина(«Дубровскій», опера Э. Ф. Направника, 1-я картина 1-го дѣйствія).Рисунокъ\nдѣйствія).Рисунокъ художника П. Б. Ламбина.",
     "художника П. Б. Ламбина\n(«Дубровскій», опера Э. Ф. Направника, 1-я картина 1-го дѣйствія).\nРисунокъ художника П. Б. Ламбина.",
     "S0111, S0112", "repeated fragments removed"),
    ("review_1894-95_SP_opera_p018",
     "«Контредансъ»г-жа Аистова и г. Александровъ, г-жа Старостина и г. Пантелеевъ(«Дубровскій»), опера Э. Ф. Направника).",
     "«Контредансъ»\nг-жа Аистова и г. Александровъ, г-жа Старостина и г. Пантелеевъ\n(«Дубровскій», опера Э. Ф. Направника).",
     "S0115, S0116", "one closing parenthesis, as printed"),
    ("review_1896-97_MSK_ballet_p010", "феи куколь\n", "феи куколъ\n", "S0133", ""),
    ("review_1896-97_MSK_ballet_p014", "(«Фея куколь», балетъ", "(«Фея куколъ», балетъ", "S0139", ""),
    ("review_1896-97_SP_ballet_p013", "«Paysannerie normande»1)\nnormande»1) Г-жа",
     "«Paysannerie normande»\n1) Г-жа", "S0144", "repeated fragment removed"),
    ("review_1896-97_SP_ballet_p014", "Г. Гиллертъ—въ Гиллертъ—въ Гиллертъ—въ Гиллертъ—въ роли Эбремара",
     "Г. Кшесинскій 2-й—въ роли Эбремара", "S0145", "the print names Кшесинскій 2-й (structural check)"),
    ("review_1896-97_SP_ballet_p014", "Г. Гиллертъ—въ Гиллертъ—въ Гиллертъ—въ роли мажордома",
     "Г. Гиллертъ—въ роли мажордома", "S0145", "repeated words removed (structural check; reader caption 3)"),
    ("review_1897-98_MSK_ballet_p013", "Восп-ца Жвирблисъ.", "Восц-ца Жвирблисъ.",
     "S0157", "cleanly printed ц for п (printer's slip, kept)"),
    ("review_1899-00_SP_ballet_p004", "(1-я жа Павлова 2-я", "(г-жа Павлова 2-я", "S0190", ""),
    ("review_1900-01_MSK_opera_p023",
     "«Донъ-Кихотъ», бал. М. Петипа и Л. Иванова.(1-жа\nИванова.(1-жа Шишко, 1-жа Рославлева, г. Остроградской, г. Ермолаевъ, 1-жа Мендесъ 2-я).",
     "«Донъ-Кихотъ», бал. М. Петипа и Л. Иванова.\n(г-жа Шишко, г-жа Рославлева, г. Остроградской, г. Ермолаевъ, г-жа Мендесъ 2-я).",
     "S0239, S0240, S0243", "repeated fragment removed; «г-жа» ×3"),
    ("review_1900-01_SP_ballet_p012", "(1-я жа Ильина 3-я)", "(г-жа Ильина 3-я)", "S0248", ""),
    ("review_1900-01_SP_ballet_p026", "и 1-жа Чернецкая", "и г-жа Чернецкая", "S0262", ""),
    ("review_1900-01_SP_ballet_p032", "и 1-жа Спрышинская", "и г-жа Спрышинская", "S0272", ""),
    ("review_1900-01_SP_ballet_p039", "(1-я—гж. Кшесинская)", "(г-жа Кшесинская)", "S0279", ""),
    ("review_1901-02_SP_ballet_p024", "Ж. Барбье, муз. Л. Делиба.\nГ-жа Лобанова.", "Ж. Бардье, муз. Л. Делиба.\nГ-жа Лобанова.",
     "S0302", "this caption prints «Бардье» (д at 12x; printer's slip, kept); the p024 b001 caption prints «Барбье»"),
    ("review_1906-07_MSK_ballet_p005", "празднікъ. празднікъ. празднікъ. празднікъ.\nпразднікъ. празднікъ.",
     "«Конекъ-Горбунокъ», бал. Ц. Пуни.\nИванушка—г. Рябцевъ.", "S0376",
     "production's caption was a repeated body word; the whole caption read by both readers"),
]


# Third reading (third_read/): spots where the first two readings disagreed or a reader marked a
# letter as uncertain. Settled where at least two of the three readings agree, none of them low
# confidence (third_read/resolved3.csv, verdict3 = third_settled). Drafted letters-only like round 1;
# the two that change spacing or punctuation are written out here. Not drafted: S0033 (a hairline
# hyphen, third reader sees none), S0375 (would delete letters the first reader saw), S0323, S0378.
THIRD_SKIP = {"S0033", "S0375", "S0082", "S0083", "S0353", "S0162", "S0297"}
THIRD_MANUAL = [
    ("review_1893-94_SP_opera_p004", "храма Исиды—декорація академика\nМ. И. Бочарова(«Аида», опера Дж. Верди, дѣйствіе 3-е).",
     "храма Изиды—декорація академика\nМ. И. Бочарова\n(«Аида», опера Дж. Верди, дѣйствіе 3-е).", "S0082, S0083",
     "«Изиды» in all three readings (the middle letters at the binding fold); the work line on its own line"),
    ("review_1897-98_SP_ballet_p012", "Г-жа Конецкая—\n«Праздникъ весны»\n(Ake-no-harou)\n(«Дочь микадо»",
     "Г-жа Конецкая—\n«Праздникъ весны»\n(Ake-no-harou)\n(«Дочь микало»", "S0162",
     "three readings «микало» in the Конецкая caption only (a cleanly printed л; printer's slip, kept); the "
     "Матвѣева and Левина captions print «микадо»"),
    ("review_1901-02_SP_ballet_p012", "«Сильвія», бал. Ж. Барбье, муз. Л. Делиба.\nГ. Гердтъ",
     "«Силъвія», бал. Ж. Барбье, муз. Л. Делиба.\nГ. Гердтъ", "S0297",
     "three readings «Силъвія» in the Гердтъ caption only (ъ printed for ь; printer's slip, kept); the Гордова "
     "caption prints «Сильвія»"),
    ("review_1903-04_MSK_ballet_p021", "Актъ III, картина I.", "Актъ III, карт. VI.", "S0353",
     "first and third readings «карт. VI.» (broken V), second «карт. II.»"),
]


def third_rules(blocks) -> list[dict]:
    import resolve as RS
    t = pd.read_csv(HERE / "third_read" / "resolved3.csv", dtype=str).fillna("")
    fields = {p: list(g.text) + list(g.caption_text) for p, g in blocks.groupby("page_id")}
    caps = {p: [c for c in g.caption_text if c] for p, g in blocks.groupby("page_id")}
    out = []
    for x in t[(t.verdict3 == "third_settled") & ~t["item"].isin(THIRD_SKIP)].itertuples():
        votes = [x.r1, x.r2, x.r3]
        maj = max(votes, key=lambda v: sum(RS.key(v) == RS.key(w) for w in votes))
        hits = [(c, m) for c in caps.get(x.page_id, []) for m in RS.locate(c, x.production)]
        res = RS.draft(hits[0][0], fields[x.page_id], hits[0][1], maj, "", x.production) if len(hits) == 1 else None
        if not res:
            print("  THIRD not drafted:", x.item, x.page_id, x.production, "->", maj)
            continue
        out.append(dict(find=res[0], replace=res[1], scope_page_prefix=x.page_id, expected=1,
                        evidence=f"Captions audit 2026-11-30, third reading, item {x.item}: at least two of three blind "
                                 f"readings agree on «{maj}» (first «{x.r1}», second «{x.r2}», third «{x.r3}»); crops "
                                 f"outputs/reviews/caption_audit/second/{x.item}.png, third/{x.item}.png. {x.note3}".strip()))
    for pid, find, repl, items, note in THIRD_MANUAL:
        out.append(dict(find=find, replace=repl, scope_page_prefix=pid, expected=1,
                        evidence=f"Captions audit 2026-11-30, third reading, items {items}: {note}; crops "
                                 "outputs/reviews/caption_audit/second/, third/."))
    return out


def main() -> None:
    res = pd.read_csv(HERE / "resolved.csv", dtype=str).fillna("").set_index("item")
    blocks = pd.read_csv(C.ROOT / "outputs/reviews/merged_full/review_block.csv", dtype=str, keep_default_na=False)
    fields = {p: list(g.text) + list(g.caption_text) for p, g in blocks.groupby("page_id")}
    reads = C.load_readings(HERE / "readings")
    nows = lambda s: re.sub(r"\s", "", s)
    rules, problems = [], []

    for it in LAYOUT_ITEMS:
        pid = res.loc[it, "page_id"]
        caps = [c["text"] for c in reads[pid]["captions"] if c.get("text")]
        for b in blocks[(blocks.page_id == pid) & (blocks.caption_text != "")].itertuples():
            cand = [t for t in caps if nows(t) == nows(b.caption_text)]
            if len(cand) == 1 and cand[0] != b.caption_text:
                if not any(r["find"] == b.caption_text for r in rules):
                    rules.append(dict(find=b.caption_text, replace=cand[0], scope_page_prefix=pid, expected=1,
                                      evidence=f"Captions audit 2026-11-30, round 2, item {it}: line breaks only. The "
                                               "first reader's transcription equals production character for character "
                                               "once whitespace is ignored; both blind readings agree on the words at "
                                               "the disputed spot."))
        if not any(r["scope_page_prefix"] == pid for r in rules):
            problems.append((it, pid, "no block equal to a reading once whitespace is ignored"))

    for pid, find, repl, items, note in MANUAL:
        rules.append(dict(find=find, replace=repl, scope_page_prefix=pid, expected=1,
                          evidence=f"Captions audit 2026-11-30, round 2, items {items}: both blind readings of the scan "
                                   f"agree; crops outputs/reviews/caption_audit/crops/{pid}__c*.png, second/<item>.png. "
                                   f"{note}".strip()))

    rules += third_rules(blocks)

    for r in rules:
        n = sum(v.count(r["find"]) for v in fields[r["scope_page_prefix"]])
        if n != 1:
            problems.append((r["scope_page_prefix"], r["find"][:50], f"occurs {n} times on the page"))
    out = HERE / "proposed_corrections_2.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["find", "replace", "scope_page_prefix", "expected", "evidence"])
        w.writeheader()
        w.writerows(rules)
    print(len(rules), "rules ->", out.name)
    for p in problems:
        print("  PROBLEM", p)


if __name__ == "__main__":
    main()
