"""Full re-read audit, Repertoire 1890-91, group 6: accents and punctuation as printed (findings.md, slip 6).

Two blind readers (one, where said in findings.md) disagreed with the stored text in each cell below, and Claude zoomed
each one on the scan (outputs/full_reread_audit_2026-12-24/repertoire/images; finding aid, not RG's reading;
evidence_rep_1890-91_group6.png). One field of one work changes per edit, to the printed form; row order and event ids
are unchanged. Misprinted titles keep their work through rows in pipeline/entity_curation/work_title_aliases.csv
(«La Dedicace», «тамь», «слѣдамь»); «plait» is the only form this work is ever printed in, so it is not an alias.
Genre variants fold to the same work identity (art form + script), so no work splits. Every edit asserts the stored
value first, so a re-run reports "already" instead of editing twice.

Held, NOT edited here (uncertain on the scan, for RG at the volume): 21 Dec Мих. «Са́моруковы» (a mark over the а:
stress mark or speck); 23 Nov Мих. «Цѣпи, др» (a faint dot where the stop would be).
Not edited here (a convention question for RG): the final stop of genre-less titles, «Гимнъ.» and «Tempête.».

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1890-91_group6.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-24 (two blind readers + scan zoom)"
FILLE = "Votre Fille s’il vous plaît"

# event_id, title of the work (as stored), field, stored value, printed value
EDITS = [
    ("repertoire_1890-91_pair006__s072", FILLE, "work_title", FILLE, "Votre Fille s’il vous plait"),   # 6 Oct 1890 Мих.
    ("repertoire_1890-91_pair006__s075", FILLE, "work_title", FILLE, "Votre Fille s’il vous plait"),   # 7 Oct
    ("repertoire_1890-91_pair006__s081", FILLE, "work_title", FILLE, "Votre Fille s’il vous plait"),   # 9 Oct
    ("repertoire_1890-91_pair006__s057", FILLE, "work_title", FILLE, "Votre Fille s’il vous plait"),   # 11 Oct
    ("repertoire_1890-91_pair006__s057", "Votre Fille s’il vous plait", "genre", "com.", "com"),       # 11 Oct: no stop
    ("repertoire_1890-91_pair014__s064", "La Dédicace", "work_title", "La Dédicace", "La Dedicace"),  # 27 Dec Мих.
    ("repertoire_1890-91_pair010__s042", "Бѣда отъ нѣжнаго сердца", "genre", "вод.", "в."),          # 4 Nov Алекс. веч.
    ("repertoire_1890-91_pair018__s058", "Ma Cousine", "genre", "com.", "com,"),                      # 2 Feb 1891 Мих. веч.
    ("repertoire_1890-91_pair020__s113", "Балъ-маскарадъ", "genre", "оп.", "оп,"),                    # 25 Feb Большой веч.
    ("repertoire_1890-91_pair020__s053", "Гдѣ тонко тамъ и рвется", "work_title",
     "Гдѣ тонко тамъ и рвется", "Гдѣ тонко тамь и рвется"),                                          # 26 Feb Мих. утро
    ("repertoire_1890-91_pair020__s086", "По кровавымъ слѣдамъ", "work_title",
     "По кровавымъ слѣдамъ", "По кровавымъ слѣдамь"),                                                # 20 Feb Малый
    ("repertoire_1890-91_pair020__s094", "Рюи Блазъ", "genre", "др.", "др"),                          # 22 Feb Малый
    ("repertoire_1890-91_pair012__s067", "Виндзорскія проказницы", "genre", "ком.", "ком"),           # 3 Dec 1890 Малый
]


def load(pg):
    p = RAW / f"{pg}.raw.json"; t = p.read_text(encoding="utf-8"); d = json.loads(t)
    for ind in (2, 4, 1, None):
        for ea in (False, True):
            for tr in ("", "\n"):
                if json.dumps(d, indent=ind, ensure_ascii=ea) + tr == t:
                    return p, d, (ind, ea, tr)
    raise SystemExit(f"format not recognised: {p}")


pages, n, already = {}, 0, 0
for eid, title, field, old, new in EDITS:
    pg, s = eid.split("__"); i = int(s[1:]) - 1
    if pg not in pages:
        pages[pg] = load(pg)
    S = pages[pg][1]["sessions"][i]
    cur_title = new if field == "work_title" else title
    done = [w for w in S["works"] if w["work_title"] == cur_title and w.get(field) == new]
    if len(done) == 1:
        already += 1; print("already", eid, field, new); continue
    hits = [w for w in S["works"] if w["work_title"] == title and w.get(field) == old]
    assert len(hits) == 1, (eid, [(w["work_title"], w.get("genre")) for w in S["works"]])
    hits[0][field] = new
    what = "title" if field == "work_title" else f"genre of «{title}»"
    S["_fix_note"] = (S["_fix_note"] + "; " if S.get("_fix_note") else "") + f"{TAG}: {what} «{old}» -> «{new}» (as printed)"
    n += 1
    print(eid, S["date_text"], S["theater"], what, f"«{old}» -> «{new}»")

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
