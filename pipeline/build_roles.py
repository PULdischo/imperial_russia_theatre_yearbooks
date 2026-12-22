"""Roles in the dancers' lists: fold printings into role records, propose the rest (role matching stage 2).

docs/role_matching_plan.md, "### 2. Fold automatically and propose groups". Fills three entities tables
(pipeline-internal, not published):

* ``entities.role``           one row per role: a work plus a folded key. role_id = uuid5(work_id | folded key).
* ``entities.role_link``      one row per DISTINCT printed form (work_id, printed role text) -> role_id. Keyed on text,
                              never on a tally/credit/entry id (the issue #131 trap, plan "Corrected 2026-12-21").
* ``entities.role_candidate`` pairs of roles in the same work that may be one part: proposals only, never merged here.
                              A pair's status (pending / accepted / rejected) comes from RG's rulings in
                              pipeline/entity_curation/role_aliases.csv, keyed on work_id + the two folded keys;
                              the build stops on a ruling that matches no pair or contradicts a chain of 'same'.
* ``entities.role_credit``    one row per role credit of this build (credit_id = research tally_id) -> work, role and
                              role group, with the printed role it was built from. Rebuilt from scratch every run,
                              never curated; build_research_model.py stops if a credit's printed role no longer
                              matches (raw changed since this script ran: re-run it).

Stage 4 (2026-12-22, RG "Build stage 4 now"): the 'same' rulings join folded roles into a role GROUP, the part
research.role publishes. role_group_id = the role_id of the group's most-credited folded role (ties: the smaller key),
so it stays put while later rulings add smaller printings to the group. 'different' and 'held' pairs stay apart:
an unruled pair is two roles, the cautious default.

Rules (RG via the plan and the stage 2 brief, 2026-12-22):

* A role belongs to one work. The work of each list title is stage 1's: the ruled rows of
  ``pipeline/entity_curation/list_title_works.csv`` first, else the work-title rules of build_entities
  (``_match_key``, ``work_title_aliases.csv``); where a title names several works, the only one of them the Repertoire
  gives in that season and city. The build stops if any list title is left without exactly one work.
* Automatic grouping uses ONLY: ѣ->е, і->и, word-final ъ dropped, hyphens/dashes as spaces, full stops dropped,
  spacing collapsed. Nothing else (not case, not ѳ, not ё, not commas, not word order). The fold is a key: every
  printed form is stored as printed in role_link, and display_name is the most common printing.
* Everything else is a proposal: near-spellings, a role with and without its descriptor, reordered words
  («королева-мать» is not «мать королевы»), and pairs that differ only in what the fold leaves alone (case, ѳ, ё,
  commas, other punctuation).

Reads raw/analysis/entities, plus research.work.art_form (a work-level property, only to tell the opera «Фаустъ» from
the ballet when list_title_works.csv names an art form). Writes nothing outside the three tables, and writes the
proposals worksheet when --worksheet is given. Additive and safe to re-run.

    uv run python pipeline/build_roles.py --db <copy>.duckdb --worksheet docs/eval/role_matching/role_proposals_<date>.csv
"""
from __future__ import annotations

import argparse
import collections
import csv
import re
import sys
import unicodedata
import uuid
from pathlib import Path

import duckdb

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_entities as be  # noqa: E402  (_match_key, _title_key, _strip_genre_suffix, NAMESPACE)

ROOT = Path(__file__).resolve().parent.parent
LIST_TITLE_WORKS = ROOT / "pipeline" / "entity_curation" / "list_title_works.csv"
WORK_TITLE_ALIASES = ROOT / "pipeline" / "entity_curation" / "work_title_aliases.csv"
# RG's rulings on proposed pairs (stage 3). One row per pair, keyed on work_id + the two folded keys (auto_key), never
# on a row id. ruling = same (one part) | different (two parts) | held (RG has seen it and set it aside: neither merged
# nor split, status "held"). The status of entities.role_candidate comes from here.
ROLE_ALIASES = ROOT / "pipeline" / "entity_curation" / "role_aliases.csv"
ROLE_ALIASES_FIELDS = ["work_id", "work", "key_a", "key_b", "printing_a", "printing_b", "kind", "ruling", "basis",
                       "rg_words", "date"]


def load_role_aliases(path: Path = ROLE_ALIASES) -> dict[tuple, dict]:
    """(work_id, key_a, key_b) with key_a < key_b -> the ruling row. Stops on a duplicate or an unknown ruling."""
    if not path.exists():
        return {}
    out: dict[tuple, dict] = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            a, b = sorted((r["key_a"], r["key_b"]))
            k = (r["work_id"], a, b)
            if r["ruling"] not in ("same", "different", "held"):
                raise SystemExit(f"role_aliases.csv: ruling must be same/different/held, got {r['ruling']!r} for {k}")
            if k in out:
                raise SystemExit(f"role_aliases.csv: pair ruled twice: {k}")
            out[k] = r
    return out

# ----------------------------------------------------------------------------------------------- folds

_AUTO_FOLD = str.maketrans({"ѣ": "е", "Ѣ": "Е", "і": "и", "І": "И"})
_DASHES = re.compile(r"[-‐‑‒–—―]")
_WS = re.compile(r"\s+")


def auto_key(role: str) -> str:
    """The automatic grouping key. Only ѣ/е, і/и, final ъ, hyphens, stops and spacing (RG's stage 2 brief)."""
    s = unicodedata.normalize("NFC", role).translate(_AUTO_FOLD)
    s = _DASHES.sub(" ", s).replace(".", " ")
    s = _WS.sub(" ", s).strip()
    return " ".join(w[:-1] if len(w) > 1 and w[-1] in "ъЪ" else w for w in s.split(" "))


_LOOSE_FOLD = str.maketrans({"ѳ": "ф", "Ѳ": "Ф", "ё": "е", "Ё": "Е", "ѵ": "и", "Ѵ": "И"})


def loose_key(akey: str) -> str:
    """For PROPOSING only: the auto key, also case-, ѳ-, ё-, final-ь- and punctuation-blind."""
    s = akey.translate(_LOOSE_FOLD).lower()
    s = re.sub(r"[^\w\s]", " ", s)
    s = _WS.sub(" ", s).strip()
    return " ".join(w[:-1] if len(w) > 1 and w[-1] in "ь" else w for w in s.split(" "))


def levenshtein(a: str, b: str, cap: int = 3) -> int:
    """Edit distance, giving up (returning cap) once it exceeds cap - 1."""
    if abs(len(a) - len(b)) >= cap:
        return cap
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        if min(cur) >= cap:
            return cap
        prev = cur
    return min(prev[-1], cap)


_ORDINAL = re.compile(r"\d+[йяеиго]{0,2}|[йяеи]|го|[ivxl]+")  # «1-я» splits to «1» + «я» in the loose key


def pattern_of(credits_a: int, credits_b: int, dancers_a: int, dancers_b: int) -> str:
    """A reading aid for batching, not a ruling."""
    if min(credits_a, credits_b) == 1 and max(credits_a, credits_b) >= 5:
        return "single printing beside a form printed 5+ times"
    if min(dancers_a, dancers_b) >= 3:
        return "both forms printed for 3+ dancers"
    return ""


def pair_kind(la: str, lb: str) -> tuple[str, int] | None:
    """Why two roles of one work are proposed together, or None. la/lb are loose keys."""
    if la == lb:
        return "same_but_case_or_punctuation", 0      # case, ѳ, ё, final ь, commas, brackets ...
    wa, wb = la.split(), lb.split()
    if sorted(wa) == sorted(wb):
        return "word_order", 0
    d = levenshtein(la, lb)
    if d <= 2 and min(len(la), len(lb)) >= 4:
        return "near_spelling", d
    short, long_ = (wa, wb) if len(wa) < len(wb) else (wb, wa)
    if short and len(short) < len(long_):
        n = len(short)
        if long_[:n] == short or long_[-n:] == short:
            extra = long_[n:] if long_[:n] == short else long_[:-n]
            if all(_ORDINAL.fullmatch(x) for x in extra):
                return "numbered_or_not", 0      # «1-я подруга Сванильды» / «подруга Сванильды»
            return "with_or_without_descriptor", 0
    if sorted(wa) != sorted(wb) and len(wa) == len(wb) and len(wa) > 1:
        if levenshtein(" ".join(sorted(wa)), " ".join(sorted(wb))) <= 2:
            return "word_order_and_spelling", 0
    return None


# ----------------------------------------------------------------------------------------------- input

def load_role_rows(con) -> list[tuple]:
    """Every role credit of the dancers' lists, with season, city and person (as research.person_performance_tally
    builds them, from analysis.person_entry_credit; city by the same rule as research.person_appearance)."""
    return con.execute(r"""
        SELECT c.credit_id, c.entry_id, pl.person_id, sp.season,
               coalesce(sp.city,
                 CASE WHEN regexp_matches(lower(coalesce(r.institution, '') || ' / ' || coalesce(r.heading_path, '')),
                                          'петербург|с[.]-п') THEN 'SP'
                      WHEN regexp_matches(lower(coalesce(r.institution, '') || ' / ' || coalesce(r.heading_path, '')),
                                          'москв|московск') THEN 'Moscow'
                      WHEN r.heading_path LIKE 'Дирекція Императорскихъ театровъ%' THEN 'both' END) AS city,
               c.label, c.role_name, TRY_CAST(rtrim(trim(c.category_credit_count_clean), '.') AS DECIMAL(9, 2))
        FROM analysis.person_entry_credit c
        JOIN analysis.person_entry r ON r.entry_id = c.entry_id
        JOIN raw.source_pages sp ON sp.page_id = r.page_id
        JOIN entities.person_link pl ON pl.entry_id = c.entry_id
        WHERE c.credit_type = 'named_work' AND nullif(trim(c.role_name), '') IS NOT NULL
    """).fetchall()


class WorkResolver:
    """Stage 1's title -> work rule (docs/role_matching_plan.md stage 1, "Done 2026-12-22")."""

    def __init__(self, con):
        be.load_printed_genres(con)
        with open(WORK_TITLE_ALIASES, encoding="utf-8") as f:
            self.alias = {r["printed_title"].strip(): r["match_as_title"] for r in csv.DictReader(f)}
        self.index: dict[str, set[str]] = collections.defaultdict(set)
        for t, w in con.execute("""SELECT p.performance_title, wl.work_id FROM raw.event_entry_performance p
                JOIN entities.work_link wl ON wl.raw_performance_id = p.performance_id
                WHERE p.performance_title IS NOT NULL""").fetchall():
            self.index[self.mk(t)].add(str(w))
        self.title: dict[str, str] = {}
        for w, t in con.execute("SELECT work_id, canonical_title FROM entities.work").fetchall():
            self.index[self.mk(t)].add(str(w))
            self.title[str(w)] = t
        self.art_form: dict[str, str] = {}
        if con.execute("""SELECT count(*) FROM information_schema.columns
                WHERE table_schema = 'research' AND table_name = 'work' AND column_name = 'art_form'""").fetchone()[0]:
            self.art_form = {str(w): a for w, a in con.execute("SELECT work_id, art_form FROM research.work").fetchall()}
        # which works the Repertoire gives in each season and city
        self.given = {(str(w), s, c) for w, s, c in con.execute("""
                SELECT DISTINCT wl.work_id, e.season, e.city FROM raw.event_entry e
                JOIN raw.event_entry_performance p ON p.event_id = e.event_id
                JOIN entities.work_link wl ON wl.raw_performance_id = p.performance_id""").fetchall()}
        with open(LIST_TITLE_WORKS, encoding="utf-8") as f:
            self.ruled = list(csv.DictReader(f))
        self.ruled_used: collections.Counter = collections.Counter()

    def mk(self, t: str) -> str:
        t = t.strip()
        return be._match_key(be._title_key(be._strip_genre_suffix(self.alias.get(t, t))))

    def _pick(self, works: set[str], season: str, city: str) -> set[str]:
        if len(works) <= 1:
            return works
        given = {w for w in works if (w, season, city) in self.given}
        return given if given else works

    def resolve(self, label: str, season: str, city: str) -> tuple[str | None, str]:
        lab = label.strip()
        for i, r in enumerate(self.ruled):
            if r["printed_title"].strip() != lab:
                continue
            if r["season"] and r["season"] != season or r["city"] and r["city"] != city:
                continue
            self.ruled_used[i] += 1
            if r["work_id"]:
                return r["work_id"], "list_title_works.csv (work_id)"
            ws = set(self.index.get(self.mk(r["match_as_title"]), set()))
            if r["art_form"] and self.art_form:
                ws = {w for w in ws if self.art_form.get(w) == r["art_form"]}
            ws = self._pick(ws, season, city)
            return (next(iter(ws)) if len(ws) == 1 else None), "list_title_works.csv"
        ws = self._pick(set(self.index.get(self.mk(lab), set())), season, city)
        if len(ws) == 1:
            n = len(self.index.get(self.mk(lab), ()))
            return next(iter(ws)), ("title" if n == 1 else "title + Repertoire season/city")
        return None, ("no work" if not ws else "several works")


# ----------------------------------------------------------------------------------------------- build

def build(con, worksheet: Path | None) -> None:
    res = WorkResolver(con)
    rows = load_role_rows(con)
    print(f"  role credits in the dancers' lists: {len(rows):,}")

    basis = collections.Counter()
    unresolved = collections.Counter()
    links = []  # (work_id, printed, akey, season, city, person_id, entry_id, credit_id)
    for credit_id, entry_id, person_id, season, city, label, role, _times in rows:
        w, how = res.resolve(label or "", season, city)
        basis[how] += 1
        if w is None:
            unresolved[(label, season, city, how)] += 1
            continue
        links.append((w, role.strip(), auto_key(role.strip()), season, city, str(person_id), entry_id, credit_id))
    for k, v in sorted(basis.items(), key=lambda x: -x[1]):
        print(f"    work found by {k}: {v:,}")
    unused = [r["printed_title"] for i, r in enumerate(res.ruled) if not res.ruled_used[i]]
    if unused:
        raise SystemExit(f"list_title_works.csv: {len(unused)} row(s) match no list title: {unused[:10]}")
    if unresolved:
        for (lab, s, c, how), n in sorted(unresolved.items(), key=lambda x: -x[1])[:30]:
            print(f"    UNRESOLVED {how}: «{lab}» {s} {c} ({n})")
        raise SystemExit(f"{sum(unresolved.values())} role credits have no single work (stage 1 should cover them all)")

    # ---- groups
    grp_forms: dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
    grp_people: dict[tuple, set] = collections.defaultdict(set)
    grp_seasons: dict[tuple, set] = collections.defaultdict(set)
    grp_cities: dict[tuple, set] = collections.defaultdict(set)
    form_rows: collections.Counter = collections.Counter()
    for w, printed, akey, season, city, pid, _e, _c in links:
        g = (w, akey)
        grp_forms[g][printed] += 1
        grp_people[g].add(pid)
        grp_seasons[g].add(season)
        grp_cities[g].add(city)
        form_rows[(w, printed)] += 1

    def role_id(g):
        return str(uuid.uuid5(be.NAMESPACE, f"role:{g[0]}|{g[1]}"))

    def display(g):
        top = grp_forms[g].most_common()
        return top[0][0], len(top) > 1 and top[0][1] == top[1][1]

    # ---- candidate pairs, within each work only
    by_work: dict[str, list[tuple]] = collections.defaultdict(list)
    for g in grp_forms:
        by_work[g[0]].append(g)
    pairs = []
    for w, gs in by_work.items():
        lk = {g: loose_key(g[1]) for g in gs}
        gs = sorted(gs, key=lambda g: g[1])
        for i, a in enumerate(gs):
            for b in gs[i + 1:]:
                k = pair_kind(lk[a], lk[b])
                if k:
                    pairs.append((a, b, k[0], k[1]))

    # the status of each proposal comes from RG's rulings in role_aliases.csv (keyed on work + both folded keys)
    rulings = load_role_aliases()
    old_status = {}
    for (w, a, b), r in rulings.items():
        st = {"same": "accepted", "different": "rejected", "held": "held"}[r["ruling"]]
        old_status[(w, a, b)] = (st, f"{r['date']} {r['basis']}".strip())
    pair_keys = {(a[0], *sorted((a[1], b[1]))) for a, b, _k, _d in pairs}
    stale = [k for k in rulings if k not in pair_keys]
    if stale:
        raise SystemExit(f"role_aliases.csv: {len(stale)} ruling(s) match no proposed pair: {stale[:10]}")
    # "same" rulings chain (A=B, B=C); a "different" pair inside one chain is a contradiction
    parent: dict[tuple, tuple] = {}

    def find(x):
        while parent.get(x, x) != x:
            x = parent[x]
        return x
    for (w, a, b), r in rulings.items():
        if r["ruling"] == "same":
            parent[find((w, a))] = find((w, b))
    clash = [(w, a, b) for (w, a, b), r in rulings.items() if r["ruling"] == "different" and find((w, a)) == find((w, b))]
    if clash:
        raise SystemExit(f"role_aliases.csv: {len(clash)} pair(s) ruled different but joined by 'same' rulings: {clash[:10]}")
    print(f"  rulings: {len(rulings):,} ({sum(r['ruling'] == 'same' for r in rulings.values()):,} same, "
          f"{sum(r['ruling'] == 'different' for r in rulings.values()):,} different, "
          f"{sum(r['ruling'] == 'held' for r in rulings.values()):,} held)")

    # ---- stage 4: role groups from the 'same' rulings
    members: dict[tuple, list] = collections.defaultdict(list)
    for g in grp_forms:
        members[find(g)].append(g)
    group_of: dict[tuple, str] = {}
    uncertain_roots = {find((w, a)) for (w, a, b), r in rulings.items()
                       if r["ruling"] == "same" and "UNCERTAIN" in (r["basis"] or "").upper()}
    uncertain: set[str] = set()
    for root, ms in members.items():
        anchor = sorted(ms, key=lambda g: (-sum(grp_forms[g].values()), g[1]))[0]
        for g in ms:
            group_of[g] = role_id(anchor)
        if root in uncertain_roots:
            uncertain.add(role_id(anchor))
    print(f"  role groups after RG's 'same' rulings: {len(members):,} "
          f"({len(grp_forms) - len(members):,} folded roles joined; {len(uncertain)} group(s) joined by an uncertain ruling)")

    # ---- write
    con.execute("DROP TABLE IF EXISTS entities.role_credit")
    con.execute("DROP TABLE IF EXISTS entities.role_candidate")
    con.execute("DROP TABLE IF EXISTS entities.role_link")
    con.execute("DROP TABLE IF EXISTS entities.role")
    con.execute("""CREATE TABLE entities.role (
            role_id UUID PRIMARY KEY, work_id UUID, folded_key VARCHAR, display_name VARCHAR, display_tie BOOLEAN,
            printed_forms INTEGER, credits INTEGER, dancers INTEGER, first_season VARCHAR, last_season VARCHAR,
            cities VARCHAR, role_group_id UUID, group_uncertain BOOLEAN)""")
    con.execute("""CREATE TABLE entities.role_link (
            work_id UUID, printed_role VARCHAR, folded_key VARCHAR, role_id UUID REFERENCES entities.role(role_id),
            credits INTEGER, role_group_id UUID, PRIMARY KEY (work_id, printed_role))""")
    con.execute("""CREATE TABLE entities.role_credit (
            credit_id VARCHAR PRIMARY KEY, printed_role VARCHAR, work_id UUID,
            role_id UUID REFERENCES entities.role(role_id), role_group_id UUID)""")
    con.execute("""CREATE TABLE entities.role_candidate (
            candidate_id UUID PRIMARY KEY, work_id UUID, key_a VARCHAR, key_b VARCHAR,
            role_a_id UUID REFERENCES entities.role(role_id), role_b_id UUID REFERENCES entities.role(role_id),
            kind VARCHAR, edit_distance INTEGER, credits_a INTEGER, credits_b INTEGER, dancers_a INTEGER, dancers_b INTEGER,
            seasons_a VARCHAR, seasons_b VARCHAR, cities_a VARCHAR, cities_b VARCHAR,
            status VARCHAR, status_note VARCHAR)""")

    def span(ss):
        ss = sorted(ss)
        return ss[0] if len(ss) == 1 else f"{ss[0]}..{ss[-1]} ({len(ss)})"

    con.executemany("INSERT INTO entities.role VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)", [
        (role_id(g), g[0], g[1], *display(g), len(grp_forms[g]), sum(grp_forms[g].values()), len(grp_people[g]),
         min(grp_seasons[g]), max(grp_seasons[g]), "|".join(sorted(grp_cities[g])),
         group_of[g], group_of[g] in uncertain) for g in grp_forms])
    con.executemany("INSERT INTO entities.role_link VALUES (?,?,?,?,?,?)", [
        (w, printed, auto_key(printed), role_id((w, auto_key(printed))), n, group_of[(w, auto_key(printed))])
        for (w, printed), n in form_rows.items()])
    con.executemany("INSERT INTO entities.role_credit VALUES (?,?,?,?,?)", [
        (c, p, w, role_id((w, akey)), group_of[(w, akey)]) for w, p, akey, _s, _ci, _pid, _e, c in links])
    cand_rows = []
    for a, b, kind, d in pairs:
        st = old_status.get((a[0], a[1], b[1]), ("pending", None))
        cand_rows.append((str(uuid.uuid5(be.NAMESPACE, f"role_candidate:{a[0]}|{a[1]}|{b[1]}")), a[0], a[1], b[1],
                          role_id(a), role_id(b), kind, d,
                          sum(grp_forms[a].values()), sum(grp_forms[b].values()),
                          len(grp_people[a]), len(grp_people[b]),
                          span(grp_seasons[a]), span(grp_seasons[b]),
                          "|".join(sorted(grp_cities[a])), "|".join(sorted(grp_cities[b])), *st))
    con.executemany("INSERT INTO entities.role_candidate VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", cand_rows)

    n_forms = len(form_rows)
    print(f"  printed forms (work + role text): {n_forms:,}; roles after the automatic fold: {len(grp_forms):,} "
          f"({n_forms - len(grp_forms):,} forms folded in); works with roles: {len(by_work):,}")
    print(f"  proposals: {len(pairs):,} " + str(dict(collections.Counter(p[2] for p in pairs))))

    if worksheet:
        worksheet.parent.mkdir(parents=True, exist_ok=True)
        cand_rows.sort(key=lambda r: (-(r[10] + r[11]), -(r[8] + r[9]), res.title.get(r[1], ""), r[2]))
        with open(worksheet, "w", encoding="utf-8", newline="") as f:
            wr = csv.writer(f)
            wr.writerow(["work", "art_form", "kind", "printing_a", "other_forms_a", "dancers_a", "credits_a", "seasons_a",
                         "cities_a", "printing_b", "other_forms_b", "dancers_b", "credits_b", "seasons_b", "cities_b",
                         "pattern", "work_id", "candidate_id", "ruling"])
            for r in cand_rows:
                ga, gb = (r[1], r[2]), (r[1], r[3])
                da, db = display(ga)[0], display(gb)[0]
                oa = "; ".join(f"{p} ({n})" for p, n in grp_forms[ga].most_common() if p != da)
                ob = "; ".join(f"{p} ({n})" for p, n in grp_forms[gb].most_common() if p != db)
                wr.writerow([res.title.get(r[1], ""), res.art_form.get(r[1], ""), r[6], da, oa, r[10], r[8], r[12],
                             r[14], db, ob, r[11], r[9], r[13], r[15],
                             pattern_of(r[8], r[9], r[10], r[11]), r[1], r[0],
                             {"accepted": "same", "rejected": "different", "held": "held"}.get(r[16], "")])
        print(f"  worksheet: {worksheet} ({len(cand_rows):,} rows)")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--db", required=True, type=Path)
    ap.add_argument("--worksheet", type=Path, default=None, help="write the proposals CSV here")
    a = ap.parse_args()
    con = duckdb.connect(str(a.db))
    build(con, a.worksheet)
    con.close()


if __name__ == "__main__":
    main()
