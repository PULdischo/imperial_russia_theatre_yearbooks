"""Full re-read audit, Repertoire 1890-91, group 1: wrong or cut title text (findings.md, "Repertoire 1890-91").

Two blind readers agreed against the stored title in each cell below, and Claude zoomed each one on the scan
(outputs/full_reread_audit_2026-12-24/repertoire/images; finding aid, not RG's reading). Only the work_title string
changes; genre, row order and event ids are unchanged. Every edit asserts the stored value first, so a re-run
reports "already" instead of editing twice.

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1890-91_group1.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-24 (two blind readers + scan zoom)"

# event_id, stored title, printed title
EDITS = [
    ("repertoire_1890-91_pair016__s017", "Русскій цирюльникъ", "Севильскій цирюльникъ"),            # 18 Jan 1891 Большой
    ("repertoire_1890-91_pair014__s014", "Лейденскій", "Іоаннъ Лейденскій"),                         # 14 Dec 1890 Большой
    ("repertoire_1890-91_pair016__s050", "Жена", "Женя"),                                            # 22 Jan 1891 Малый
    ("repertoire_1890-91_pair016__s060", "Жена", "Женя"),                                            # 24 Jan 1891 Малый
    ("repertoire_1890-91_pair020__s072", "Первое декабря или именинникъ", "Первое декабря или я именинникъ"),  # 17 Feb 1891 Алекс. веч.
    ("repertoire_1890-91_pair020__s043", "Вѣда отъ нѣжнаго сердца", "Бѣда отъ нѣжнаго сердца"),      # 18 Feb 1891 Мих.
    ("repertoire_1890-91_pair008__s096", "Севильскій обольстатель", "Севильскій обольститель"),      # 24 Oct 1890 Малый
    ("repertoire_1890-91_pair004__s055", "Разлука также наука", "Разлука таже наука"),               # 12 Sep 1890 Мих.
    ("repertoire_1890-91_pair004__s058", "Разлука также наука", "Разлука таже наука"),               # 17 Sep 1890 Мих.
    ("repertoire_1890-91_pair012__s003", "Горячія письма", "Горящія письма"),                        # 21 Nov 1890 Мих.
    ("repertoire_1890-91_pair016__s012", "Старое старится молодое ростеть", "Старое старится молодое ростетъ"),  # 16 Jan 1891 Алекс.
    ("repertoire_1890-91_pair014__s076", "Случайно случившийся случай", "Случайно случившійся случай"),  # 21 Dec 1890 Малый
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
for eid, old, new in EDITS:
    pg, s = eid.split("__"); i = int(s[1:]) - 1
    if pg not in pages:
        pages[pg] = load(pg)
    S = pages[pg][1]["sessions"][i]
    titles = [w["work_title"] for w in S["works"]]
    if titles.count(new) == 1 and old not in titles:
        already += 1; print("already", eid, new); continue
    hits = [w for w in S["works"] if w["work_title"] == old]
    assert len(hits) == 1, (eid, titles)
    hits[0]["work_title"] = new
    S["_fix_note"] = (S["_fix_note"] + "; " if S.get("_fix_note") else "") + f"{TAG}: title «{old}» -> «{new}» (misread)"
    n += 1
    print(eid, S["date_text"], S["theater"], f"«{old}» -> «{new}»")

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
