"""Final-stop convention for genre-less Repertoire titles (RG 2027-01-02, "option 2").

The question deferred since 1890-91 ("Not now"): the print ends most bill lines with a stop. Where a genre follows the
title the stop sits in the genre field and is kept as printed (the audit's genre rule: «пьеса.», «пьеса,», «сюита·»).
Where no genre follows -- bare titles («Гимнъ.») and scope lines («3-е д. бал. Раймонда.») -- the stop would sit at the
end of work_title, and the database stored it only sometimes («Гимнъ» 150 v «Гимнъ.» 14 at the 1890-91 count).

RG's ruling: store bare titles and scope lines WITHOUT the line-ending stop, everywhere. Each cell edited here gets a
_fix_note recording the printed stop, so the print stays recoverable from raw.

Kept (not stripped):
- stops that end an abbreviation (removing them would damage the word): ABBREV below;
- titles followed by a descriptive phrase that stands for the genre (RG 2027-01-02 "Keep the stop": it is genre text in
  the title field, and keeps its stop if ever split into the genre field): PHRASE below.
Final commas and semicolons are not stops and are not touched. A final raised point «·» is a stop form and is stripped.
Applies to every genre-less work in every repertoire_*.raw.json page.
"""

import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
NOTE = ("final-stop convention (RG 2027-01-02): title «{t}» printed with a final «{c}»; stored without it "
        "(bare titles and scope lines carry no line-ending stop)")

ABBREV = {
    "... so ich dir! Schausp.", "Bloomfield and C⁰.", "Chéri! vaud.", "De 1 h. à 3 h.", "Дивертис.",
    "Женитьба, соверш. невѣроят. соб.", "Марія Стюартъ, 3-й актъ изъ траг.",
    "Не бывать-бы счастью, да несчастье помогло, оперет.", "Ночное, лѣтняя сц.",
    "Послѣдняя жертва, 1, 2, 4 и 5 дѣйствія изъ ком.", "Послѣдняя жертва, 1, 2, 4 и 5 дѣйствія изъ ком·",
}
PHRASE = {
    "Вожди, пять эпизодовъ изъ жизни.", "Вожди, эпизоды изъ жизни.",
    "Холопы, картины изъ семейной хроники.", "Холопы, пять картинъ изъ семейной хроники.",
    "Наканунѣ, возможный случай.", "Женитьба, соверш. невѣроятное событіе.", "Послѣдняя жертва, четыре дѣйствія комедіи.",
    "Золото Рейна, прологъ къ трилогіи.", "Tais-toi, mon coeur, pièce.", "Colombine, Basazzade.",
    "Monsieur Lambert, marchand de tableaux.",
    "Памяти Н. А. Полевого, лекція проф. И. А. Шляпкина.", "Памяти князя А. А. Шаховского, лекція проф. И. А. Шляпкина.",
    "Раскольниковъ и Порфирій Петровичъ, двѣ сцены изъ ром. Преступленіе и наказаніе.",
    "1613 г. Избраніе на царство Царя Михаила Ѳеодоровича Романова, сказаніе въ лицахъ.",
    "1613 г. —избраніе на царство Царя Михаила Ѳеодоровича Романова, сказаніе въ лицахъ.",
    "1-я сцена 2-го д. изъ драмат. хроники А. Н. Островскаго. «Козьма Захарьичъ Мининъ Сухорукъ», 1613 годъ. Избраніе на "
    "царство Царя Михаила Ѳеодоровича Романова, сказаніе въ лицахъ.",
    "Братья Карамазовы (вторая часть).", "Братья Карамазовы (вторая часть, отрывокъ изъ романа).",
    "Братья Карамазовы (первая часть отрывковъ изъ романа).", "Братья Карамазовы (первая часть).",
    "Снѣгурочка (Весенняя сказка).",
}


def load(p):
    t = p.read_text(encoding="utf-8"); d = json.loads(t)
    for ind in (2, 4, 1, None):
        for ea in (False, True):
            for tr in ("", "\n"):
                if json.dumps(d, indent=ind, ensure_ascii=ea) + tr == t:
                    return d, (ind, ea, tr)
    raise SystemExit(f"format not recognised: {p}")


n, kept, pages, seen_keep = 0, 0, 0, set()
for p in sorted(RAW.glob("repertoire_*.raw.json")):
    if re.search(r" \d+\.raw\.json$", p.name):
        continue
    d, fmt = load(p); changed = False
    for i, s in enumerate(d.get("sessions") or [], 1):
        for w in s.get("works") or []:
            t = w.get("work_title") or ""
            if (w.get("genre") or "").strip() or t != t.rstrip():
                continue
            if not (t.endswith(("·",)) or (t.endswith(".") and not t.endswith(".."))):
                continue
            if t in ABBREV or t in PHRASE:
                kept += 1; seen_keep.add(t); continue
            c = t[-1]; new = t[:-1].rstrip()
            w["work_title"] = new
            s["_fix_note"] = (s["_fix_note"] + "; " if s.get("_fix_note") else "") + NOTE.format(t=t, c=c)
            n += 1; changed = True
            print(p.name[:-9], i, s.get("date_text"), s.get("theater"), f"«{t}» -> «{new}»")
    if changed:
        pages += 1
        if "--write" in sys.argv:
            p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
missing = (ABBREV | PHRASE) - seen_keep
assert not missing, f"keep-list entries not found (already edited or renamed?): {missing}"
print(n, "stripped,", kept, "kept;", pages, "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
