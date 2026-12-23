#!/usr/bin/env python3
"""The stored-text misreads logged in ../scan_readings.csv (stored_text_error), located in the production review text.

Each item: the credit it was noticed on, the stored string as the audit quoted it, and the audit's reading of the print.
Every occurrence of the stored string on that credit's page (both text and caption_text) becomes a spot, so a
correction is never written for one copy while another copy on the page goes unread. Writes spots.csv and a blind
worksheet (the stored string masked). Read-only on production.
"""
import csv
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[3]
csv.field_size_limit(10 ** 9)

# (item, credit_id, stored, audit_print)
ITEMS = [
    ("M01", 8, "Триключенія", "Приключенія"),
    ("M02", 75, "Крузетъ", "Круазетъ"),
    ("M03", 90, "и др.", "и друг."),
    ("M04", 262, "О. Кони", "Ѳ. Кони"),
    ("M05", 297, "Воронина г-я", "Воронина 1-я"),
    ("M06", 297, "тасіо—Діаволино", "тасю—Діаволино"),
    ("M07", 355, "(Лебединое озеро)", "(Лебединое озеро»"),
    ("M08", 472, "Bohémiennes", "Bohemiennes"),
    ("M09", 482, "Сентъ-Жоржа", "Сенъ-Жоржа"),
    ("M10", 891, "Сандрільон", "Сандрильон"),
    ("M11", 1108, "Сень-Леона классъ", "Сенъ-Леона класть"),
    ("M12", 1110, "Сень-Леономъ", "Сенъ-Леономъ"),
    ("M13", 1122, "Хань", "Ханъ"),
    ("M14", 1122, "хань", "ханъ"),
    ("M15", 1122, "Живриблисъ", "Жвирблисъ"),
    ("M16", 1122, "Ёршъ", "Ершъ"),
    ("M17", 1122, "неповиновеные", "неповиновенье"),
    ("M18", 1125, "Императорскаго Театральнаго", "Импреаторскаго Театральнаго"),
    ("M19", 1198, "Россі", "Росси"),
    ("M20", 1270, "Царь Герцога", "Паркъ Герцога"),
    ("M21", 1314, "празднікъ", "праздникъ"),
    ("M22", 1447, "старого балета", "стараго балета"),
    ("M23", 1469, "Минъ-", "Мин-"),
    ("M24", 1472, "Гримальды", "Гримальди"),
    ("M25", 1472, "Лапилинь", "Лащилинъ"),
    ("M26", 1476, "Гримальды", "Гримальди"),
    ("M27", 1479, "Въ 5-мъ актѣ", "Въ 3-мъ актѣ"),
    ("M28", 1480, "Гримальды", "Гримальди"),
    ("M29", 1482, "Гримальды", "Гримальди"),
    ("M30", 1513, "участиемъ", "участіемъ"),
    ("M31", 1625, "участиемъ", "участіемъ"),
    ("M32", 1690, "Копшини", "Коппини"),
    ("M33", 1891, "b)", "б)"),
    ("M34", 1891, "Pas d’action — г-жи Гримальди", "4) Pas d’action — г-жи Гримальди"),
    ("M35", 1939, "Федо-", "Ѳедо-"),
    ("M36", 1941, "Федоровъ 1-й", "Ѳедоровъ 1-й"),
    ("M37", 1942, "Федорова 2-я", "Ѳедорова 2-я"),
    ("M38", 1945, "Федорова 2-я", "Ѳедорова 2-я"),
    ("M39", 1946, "Федорова 2-я", "Ѳедорова 2-я"),
    ("M40", 2068, "Сень-Леона", "Сенъ-Леона"),
    ("M41", 2068, "Горбуночь", "Горбунокъ"),
    ("M42", 2154, "участиемъ", "участіемъ"),
    ("M43", 2309, "этюд ", "этюдъ "),
    ("M44", 2322, "поставлены", "поставленны"),
    ("M45", 2412, "Павильонъ", "Павильйонъ"),
    ("M46", 2511, "буквалномъ", "буквальномъ"),
]
CTX = 60


def main() -> None:
    ws = {int(r["credit_id"]): r for r in csv.DictReader(open(HERE.parent / "worksheet.csv", encoding="utf-8"))}
    pages = {p["page_id"]: p for p in csv.DictReader(open(ROOT / "outputs/reviews/merged_full/review_page.csv", encoding="utf-8"))}
    blocks = {}
    for b in csv.DictReader(open(ROOT / "outputs/reviews/merged_full/review_block.csv", encoding="utf-8")):
        blocks.setdefault(b["page_id"], []).append(b)
    rows, seen = [], set()
    for item, cid, stored, audit in ITEMS:
        pid = ws[cid]["page_id"]
        n = 0
        for b in blocks[pid]:
            for fld in ("text", "caption_text"):
                v = b[fld] or ""
                i = v.find(stored)
                while i >= 0:
                    key = (b["block_id"], fld, i, stored)
                    if key not in seen:
                        seen.add(key)
                        n += 1
                        rows.append(dict(spot=f"{item}.{n}", item=item, credit_id=cid, page_id=pid,
                                         folio=pages[pid]["printed_folio"], block_id=b["block_id"], field=fld, offset=i,
                                         stored=stored, audit_print=audit,
                                         left=v[max(0, i - CTX):i].replace("\n", " ⏎ "),
                                         right=v[i + len(stored):i + len(stored) + CTX].replace("\n", " ⏎ ")))
                    i = v.find(stored, i + 1)
        if n == 0:
            rows.append(dict(spot=f"{item}.0", item=item, credit_id=cid, page_id=pid, folio=pages[pid]["printed_folio"],
                             block_id="", field="", offset="", stored=stored, audit_print=audit, left="NOT FOUND", right=""))
    with open(HERE / "spots.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(len(rows), "spots;", sum(r["left"] == "NOT FOUND" for r in rows), "not found")


if __name__ == "__main__":
    main()
