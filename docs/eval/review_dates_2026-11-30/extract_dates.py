"""Every day-month date printed in the season reviews, compared with the Repertoire (item 4, RG 2026-11-30).

Read-only on the production database. Writes `dates.csv` (one row per printed day) next to this script.

A date is found as a RUN of tokens joined only by separators («,», «;», «и», «г.», «года» …):
  before-style  «15-го и 22-го сентября», «13-го февраля 1905 г.»  -> days attach to the month AFTER them
  after-style   «Января 9-го, 20-го, февраля 13-го»,
                «1905 г. октября 11, 25; декабря 4»               -> days attach to the month BEFORE them
The style is set by the run's first non-year token. A number that ends a before-style run with no month after it
(«15 сентября 3 раза») is not a date.

Year: an explicit year in the run governs the months after it (after-style) or the dates before it (before-style);
otherwise the season rule of pipeline/build_review_assertions.py (August..December = first year).

Each date is then compared with research.event / research.performance for that city and day, and with the works the
review names in the same block (research.review_mention, mention_type 'work', linked), nearest first.
"""
from __future__ import annotations

import collections
import csv
import re
import sys
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "pipeline"))
from build_review_assertions import julian_days_in_month, season_years  # noqa: E402
from match_review_mentions import reflow  # noqa: E402  (mention offsets are on reflowed text)

OUT = Path(__file__).with_name("dates.csv")
DB = ROOT / "outputs/full_run/imperial_theaters.duckdb"

MONTH_STEMS = [("январ", 1), ("янв.", 1), ("феврал", 2), ("февр.", 2), ("фев.", 2), ("март", 3), ("мар.", 3),
               ("апрѣл", 4), ("апрел", 4), ("апр.", 4), ("іюн", 6), ("июн", 6), ("іюл", 7), ("июл", 7),
               ("август", 8), ("авг.", 8), ("сентябр", 9), ("сент.", 9), ("сен.", 9), ("октябр", 10), ("окт.", 10),
               ("ноябр", 11), ("нояб.", 11), ("ноя.", 11), ("декабр", 12), ("дек.", 12)]
MAY = {"мая", "май", "маѣ", "маемъ"}

TOKEN = re.compile(
    r"(?P<year>(?<![\d\w])1[5-9]\d\d(?!\d))"
    r"|(?P<day>(?<![\d\w.,])\d{1,2}(?:\s*-\s*(?:го|ro|e|е|ое|aго|аго)|го)?(?![\w\d]|[.,]\d))"
    r"|(?P<word>[А-Яа-яЁёІіѢѣѲѳѴѵ]+\.?)",
)
SEP = re.compile(r"^(?:[\s,;()—–-]|и(?=\s|$)|по(?=\s|$)|г\.|гг\.|года|году|годъ)*$")


FOLD = str.maketrans({"ѣ": "е", "і": "и", "ѳ": "ф", "ѵ": "и", "ё": "е", "й": "и"})
QUOTE = re.compile(r"«([^«»]{2,80})»|„([^„“”]{2,80})[“”]")
PERSONNEL = re.compile(r"скончал|умер|родил|зачислен|назначен|уволен|поступил|оставил|пенси|похорон|кончин|"
                       r"вступил|принят|переведен|выпущен|экзамен|репетиц|контракт|рапорт|приказ|письм|отношені|телеграм|подписан|"
                       r"пожалован|награжд|отпуск|службу|службы|утвержден", re.I)


def fold(t: str) -> str:
    t = t.lower().translate(FOLD).replace("-\n", "").replace("\n", " ")
    t = re.sub(r"[^\w ]", " ", t)
    t = re.sub(r"ъ\b", "", t)
    return re.sub(r"\s+", " ", t).strip()


def stem(t: str) -> str:
    """Folded, each word cut by two letters (declension: «Жизнью за Царя» ~ «Жизнь за Царь»), spaces dropped
    («Въдеревнѣ» as printed)."""
    return "".join(w[:-2] if len(w) >= 6 else w for w in fold(t).split())


def title_hit(quotes: list[str], titles: list[str]) -> list[str]:
    out = []
    for t in titles:
        ft = stem(t)
        if len(fold(t)) < 4:
            continue
        for q in quotes:
            fq = stem(q)
            if len(fold(q)) >= 4 and (fq in ft or ft in fq or fold(q) in fold(t) or fold(t) in fold(q)):
                out.append(t)
                break
    return out


def month_of(word: str) -> int | None:
    w = word.lower()
    if w.rstrip(".") in MAY:
        return 5
    for stem, n in MONTH_STEMS:
        if stem.endswith("."):
            if w == stem:
                return n
        elif w.startswith(stem):
            return n
    return None


def runs(text: str):
    """Yield lists of (kind, value, start, end) tokens joined only by separators."""
    toks = []
    for m in TOKEN.finditer(text):
        if m.group("year"):
            toks.append(("Y", int(m.group("year")), m.start(), m.end()))
        elif m.group("day"):
            toks.append(("D", int(re.match(r"\d+", m.group("day")).group()), m.start(), m.end()))
        else:
            mo = month_of(m.group("word"))
            if mo:
                toks.append(("M", mo, m.start(), m.end()))
            else:
                toks.append(("W", None, m.start(), m.end()))
    run = []
    for t in toks:
        if t[0] == "W":
            # «г», «года», «и», «по» are words for TOKEN but separators for a run
            if run and SEP.match(text[run[-1][3]:t[3]]):
                continue
            if run:
                yield run
            run = []
            continue
        if run and not SEP.match(text[run[-1][3]:t[2]]):
            yield run
            run = []
        run.append(t)
    if run:
        yield run


def dates_in_run(run):
    """(day, month, explicit_year or None, start, end, style) for each day in a run with at least one month."""
    if not any(k == "M" for k, *_ in run):
        return []
    first = next((k for k, *_ in run if k != "Y"), None)
    out = []
    if first == "M":  # after-style
        month, year = None, None
        for i, (k, v, s, e) in enumerate(run):
            if k == "Y":
                # «… декабря 6-го, 29-го 1907 г., и февраля 10-го и 23-го 1908 г.»: a year after days closes them;
                # «1905 г. октября 11, 25»: a year before a month opens it
                open_rows = [j for j, r in enumerate(out) if r[2] is None]
                for j in open_rows:
                    out[j] = out[j][:2] + (v,) + out[j][3:]
                nxt = run[i + 1] if i + 1 < len(run) else None
                # it opens the next month only if it closed nothing («1905 г. октября 11, 25; … 1906 г. февраля 8»)
                year = v if (nxt and nxt[0] == "M" and not open_rows) else None
            elif k == "M":
                month = v
            elif k == "D" and month:
                # a mixed list switches style: «ноября 7-го 1907 г. и 22-го февраля 1908 г.» -- a day directly before a
                # month that no day follows belongs to that month (and to the year after it)
                nxt = run[i + 1] if i + 1 < len(run) else None
                after_nxt = run[i + 2] if i + 2 < len(run) else None
                if nxt and nxt[0] == "M" and (after_nxt is None or after_nxt[0] != "D"):
                    y2 = after_nxt[1] if after_nxt and after_nxt[0] == "Y" else year
                    out.append((v, nxt[1], y2, s, e, "after>before"))
                else:
                    out.append((v, month, year, s, e, "after"))
    else:  # before-style
        pending = []
        # «Въ 1881 году, 11-го января», «въ 1887 г.—26 января»: a year opening the run governs the dates after it
        lead = run[0][1] if run[0][0] == "Y" else None
        for i, (k, v, s, e) in enumerate(run):
            if k == "D":
                pending.append((v, s, e))
            elif k == "M":
                for d, s0, e0 in pending:
                    out.append([d, v, None, s0, e0, "before"])
                pending = []
            elif k == "Y":
                for row in out:
                    if row[2] is None:
                        row[2] = v
        out = [tuple(r if r[2] is not None or lead is None else r[:2] + [lead] + r[3:]) for r in out]
    return out


def main():
    con = duckdb.connect(str(DB), read_only=True)
    blocks = con.execute("""
        SELECT b.block_id, b.page_id, b.block_index, b.block_type, coalesce(b.text, b.caption_text) AS text,
               p.season, p.city, p.genre, p.printed_folio
        FROM raw.review_block b JOIN raw.review_page p USING (page_id)
        WHERE coalesce(b.text, b.caption_text) IS NOT NULL
        ORDER BY p.season, p.city, p.genre, b.page_id, b.block_index""").fetchall()
    works = collections.defaultdict(list)
    for bid, cs, wid, surf in con.execute("""SELECT block_id, char_start, CAST(work_id AS VARCHAR), surface
            FROM research.review_mention WHERE mention_type = 'work' AND work_id IS NOT NULL""").fetchall():
        works[bid].append((cs, wid, surf))
    title = dict(con.execute("SELECT CAST(work_id AS VARCHAR), canonical_title FROM research.work").fetchall())
    parent = dict(con.execute("""SELECT CAST(work_id AS VARCHAR), CAST(excerpt_of_work_id AS VARCHAR)
            FROM research.work WHERE excerpt_of_work_id IS NOT NULL""").fetchall())
    ev = collections.defaultdict(list)  # (city, date) -> [(status, event_id, theater, {work ids})]
    perf = collections.defaultdict(set)
    for eid, wid in con.execute("SELECT event_id, CAST(work_id AS VARCHAR) FROM research.performance").fetchall():
        perf[eid].add(wid)
    # research.event.date is the scan-verified date; date_undate is the day as printed (a misprinted row such as
    # 1899-00 Moscow «25 Понед.» for 14 February keeps 25 there)
    for eid, city, d, status, th in con.execute("""SELECT e.event_id, e.city, e.date, e.event_status,
            t.canonical_name FROM research.event e LEFT JOIN research.theater t USING (theater_id)""").fetchall():
        ev[(city, d)].append((status, eid, th, perf.get(eid, set())))
    by_work_city = collections.defaultdict(set)  # (city, work) -> performed dates
    for (city, d), es in ev.items():
        for status, eid, th, ws in es:
            if status == "performed":
                for w in ws:
                    by_work_city[(city, w)].add(d)
                    if w in parent:
                        by_work_city[(city, parent[w])].add(d)
    covered = collections.defaultdict(set)  # city -> seasons with a Repertoire
    for city, s in con.execute("SELECT DISTINCT city, season FROM research.event").fetchall():
        covered[city].add(s)

    def fam(w):
        return {w, parent.get(w)} - {None}

    prev_block_works = {}
    prev_quotes = {}
    rows = []
    for bid, page, bix, btype, text, season, city, genre, folio in blocks:
        text = reflow(text)
        yy = season_years(season)
        bw = sorted(works.get(bid, []))
        quotes = [(m.start(), m.group(1) or m.group(2)) for m in QUOTE.finditer(text)]
        key = (page.rsplit("_p", 1)[0])
        for run in runs(text):
            for day, month, xyear, s, e, style in dates_in_run(run):
                if xyear:
                    year = xyear
                else:
                    year = yy[0] if month >= 8 else yy[1]
                valid = 1 <= day <= julian_days_in_month(year, month)
                iso = f"{year:04d}-{month:02d}-{day:02d}"
                hist = bool(xyear and xyear not in yy)
                # works named in this block, nearest before the date first, then after; else the previous block's
                before = [w for w in bw if w[0] <= s][::-1]
                after = [w for w in bw if w[0] > s]
                ctx = [w[1] for w in before + after] or prev_block_works.get(key, [])
                ctx = list(dict.fromkeys(ctx))
                day_ev = ev.get((city, iso), []) if valid else []
                performed = [x for x in day_ev if x[0] == "performed"]
                hit = [title.get(w, w) for w in ctx
                       if any(fam(w) & (x[3] | {parent.get(y) for y in x[3]}) for x in performed)]
                # titles quoted in this block (else the previous quoting block), against the day's bill
                qs = [q for _, q in quotes] or prev_quotes.get(key, [])
                bill = sorted({title.get(w, "") for x in performed for w in x[3]} - {""})
                qhit = title_hit(qs, bill) if performed else []
                # a tenure date: «(съ 1 октября 1892 г.)», «(всѣ три—1 іюня 1894 г.)» -- in parentheses, no title
                paren = re.search(r"\(([^()«»„“]{0,40})$", text[max(0, s - 40):s]) and re.match(
                    r"[^()«»]{0,40}\)", text[e:e + 40])
                pers = bool(PERSONNEL.search(text[max(0, s - 150):e + 60])) or bool(paren and xyear) or month in (6, 7)
                if hist:
                    verdict = "historical (explicit year outside the season)"
                elif pers and not (hit or qhit):
                    verdict = "personnel or document date (not a performance)"
                elif not valid:
                    verdict = "impossible day for the month"
                elif season not in covered[city]:
                    verdict = "no Repertoire for this season"
                elif hit:
                    verdict = "match: a work named nearby was performed that day"
                elif qhit:
                    verdict = "match: a title quoted nearby is on that day's bill"
                elif performed and not ctx and not qs:
                    verdict = "performances that day; no work named nearby"
                elif performed:
                    verdict = "performances that day, none of the works named nearby"
                elif any(x[0] == "not_captured" for x in day_ev):
                    verdict = "Repertoire not captured that day"
                elif day_ev:
                    verdict = "no performance that day (dark per Repertoire)"
                else:
                    verdict = "no Repertoire row that day"
                # would a one-digit change, or the neighbouring month, give a day on which a nearby work or quoted title
                # was performed? (the 3/5 misread; the 1905-06 «октября» for «сентября» print error)
                variants = []
                # the nearest work named before the date (else after; else the previous block's), and the nearest quote
                near_w = ([w[1] for w in before] or [w[1] for w in after] or prev_block_works.get(key, []))[:1]
                qb = [q for qs0, q in quotes if qs0 <= s][::-1]
                qa = [q for qs0, q in quotes if qs0 > s]
                near_q = (qb or qa or prev_quotes.get(key, [])[-1:])[:1]
                if not hist and not pers and season in covered[city] and not (hit or qhit) and (near_w or near_q):
                    ds = str(day)
                    cand = set()
                    for i in range(len(ds)):
                        for dgt in "0123456789":
                            cand.add((int(ds[:i] + dgt + ds[i + 1:]), month, "digit"))
                        if len(ds) == 2:
                            cand.add((int(ds[:i] + ds[i + 1:]), month, "drop a digit"))
                    for m2 in (month - 1 or 12, month % 12 + 1):
                        cand.add((day, m2, "month"))
                    for d2, m2, how in sorted(cand):
                        if (d2, m2) == (day, month) or d2 < 1:
                            continue
                        y2 = xyear or (yy[0] if m2 >= 8 else yy[1])
                        if d2 > julian_days_in_month(y2, m2):
                            continue
                        iso2 = f"{y2:04d}-{m2:02d}-{d2:02d}"
                        p2 = [x for x in ev.get((city, iso2), []) if x[0] == "performed"]
                        h2 = [title.get(w, w) for w in near_w
                              if any(fam(w) & (x[3] | {parent.get(y) for y in x[3]}) for x in p2)]
                        h2 = h2 or title_hit(near_q, sorted({title.get(w, "") for x in p2 for w in x[3]} - {""}))
                        if h2:
                            variants.append(f"{iso2} ({how}): {h2[0]}")
                # nearest performed date of the nearest work, for the mismatches
                near = ""
                if ctx and not hit and not hist and valid:
                    ds = sorted(by_work_city.get((city, ctx[0]), set()))
                    if ds:
                        near = min(ds, key=lambda d: abs(int(d.replace("-", "")) - int(iso.replace("-", ""))))
                rows.append({
                    "block_id": bid, "season": season, "city": city, "genre": genre, "printed_folio": folio,
                    "page_id": page, "block_type": btype, "char_start": s, "char_end": e, "printed": text[s:e], "style": style,
                    "day": day, "month": month, "explicit_year": xyear or "", "date": iso,
                    "verdict": verdict,
                    "works_nearby": " | ".join(title.get(w, w) for w in ctx[:4]),
                    "work_hit": " | ".join(hit or qhit),
                    "personnel_context": "yes" if pers else "",
                    "quoted_nearby": " | ".join(qs[:6]),
                    "nearest_date_of_first_work": near,
                    "variant_dates_that_match": " ; ".join(variants),
                    "events_that_day": " | ".join(f"{x[0]}:{x[2]}:" + "+".join(sorted(title.get(w, '?') for w in x[3]))
                                                  for x in day_ev)[:400],
                    "context": text[max(0, s - 120):e + 80].replace("\n", " "),
                })
        if bw:
            prev_block_works[key] = list(dict.fromkeys(w[1] for w in bw[::-1]))
        if quotes:
            prev_quotes[key] = [q for _, q in quotes]
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    c = collections.Counter(r["verdict"] for r in rows)
    print(len(rows), "dates")
    for k, v in c.most_common():
        print(f"{v:6}  {k}")


if __name__ == "__main__":
    main()
