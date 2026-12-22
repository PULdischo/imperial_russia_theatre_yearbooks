"""Measure the pending with_or_without_descriptor pairs against a draft merge test (role matching stage 3, step 2).

Draft test, for RG to approve (nothing is ruled by this script):
  AGAINST  one dancer's entry prints both forms in the same season (two parts danced by one person in one year).
  FOR      one dancer prints one form in one season and the other form in another season, with no entry
           printing both (the same person kept the part while the wording changed).
  NONE     neither.
Groups (by the words the longer form adds):
  1 name +/- title or epithet   short form starts with a capital, and is the first or last word(s) of the long form
  2 relational                  the long form adds подруга / слуга / жена / ... : names someone ELSE
  3 two parts in one printing   the long form joins two names («Одетта и Одиллія», «Одетта—Одиллія»)
  4 plain word, one longer form short form lower case, only one longer form in the work
  5 plain word, several longer  short form lower case, several longer forms in the work it could belong to
"""
import collections, csv, re, sys
import duckdb

db, out = sys.argv[1], sys.argv[2]
con = duckdb.connect(db, read_only=True)
RELATIONAL = re.compile(r"\b(подруг\w*|слуг\w*|жен[аы]|мат[ьи]|отец\w*|отц\w*|сын\w*|доч\w*|друг\w*|друзей|свит\w*|"
                        r"невѣст\w*|невест\w*|жених\w*|брат\w*|сестр\w*|кормилиц\w*|пажъ?|пажи|оруженос\w*|наперсниц\w*|"
                        r"приближенн\w*|придворн\w*|вассал\w*|раб\w*|служанк\w*|спутни\w*|товарищ\w*|воспитанниц\w*)\b", re.I)

cands = con.execute("""SELECT c.candidate_id, c.work_id, w.title, c.key_a, c.key_b, c.role_a_id, c.role_b_id,
        ra.display_name, rb.display_name, c.credits_a, c.credits_b, c.dancers_a, c.dancers_b
    FROM entities.role_candidate c
    JOIN entities.role ra ON ra.role_id = c.role_a_id JOIN entities.role rb ON rb.role_id = c.role_b_id
    LEFT JOIN (SELECT work_id, canonical_title AS title FROM entities.work) w ON w.work_id = c.work_id
    WHERE c.kind = 'with_or_without_descriptor' AND c.status = 'pending'""").fetchall()

cred = collections.defaultdict(set)   # auto role_id -> {(person, season, city, appearance)}
for rid, pid, s, ci, ap in con.execute("""SELECT rc.role_id, t.person_id, t.season, t.city, t.appearance_id
        FROM entities.role_credit rc JOIN research.person_performance_tally t ON t.tally_id = rc.credit_id""").fetchall():
    cred[str(rid)].add((str(pid), s, ci, ap))

# how many longer forms each short key has in its work (for groups 4/5)
longer = collections.Counter()
for c in cands:
    a, b = c[3], c[4]
    short = a if len(a.split()) < len(b.split()) else b
    longer[(c[1], short)] += 1

# partners: for each shorter role, the distinct role GROUPS (after RG's 'same' rulings) its longer forms belong to
grp = {str(r): str(g) for r, g in con.execute("SELECT role_id, role_group_id FROM entities.role").fetchall()}
partners = collections.defaultdict(set)
for (cid, w, title, ka, kb, ra, rb, *_r) in cands:
    s_r, l_r = (str(ra), str(rb)) if len(ka.split()) <= len(kb.split()) else (str(rb), str(ra))
    partners[s_r].add(grp[l_r])
REL_BEFORE = re.compile(r"^(подруг\w*|слуг\w*|жен[аы]|мат[ьи]|отец|отц\w*|сын\w*|доч\w*|друг\w*|друзей|свит\w*|"
                        r"невѣст\w*|жених\w*|брат\w*|сестр\w*|кормилиц\w*|паж\w*|оруженос\w*|наперсниц\w*|"
                        r"приближенн\w*|придворн\w*|раб\w*|служанк\w*|спутни\w*|товарищ\w*|воспитанниц\w*|няня|"
                        r"опекунъ?|рыцар\w*|кавалер\w*|одинъ|одна)\b", re.I)
TWO_PARTS = re.compile(r"\sи\s|—|она же|онъ же|въ образѣ|во образѣ|\(|,\s*[Фф]ея\s|,\s*Дульц", re.I)
rows = []
for (cid, w, title, ka, kb, ra, rb, da, db_, ca, cb, na, nb) in cands:
    if len(ka.split()) <= len(kb.split()):
        sk, lk, sd, ld, sr, lr = ka, kb, da, db_, str(ra), str(rb)
    else:
        sk, lk, sd, ld, sr, lr = kb, ka, db_, da, str(rb), str(ra)
    head = lk.lower().split()[0]
    short_first = lk.lower().startswith(sk.lower())
    if TWO_PARTS.search(ld):
        grp_ = "C two parts or a disguise in one printing"
    elif (re.fullmatch(r"(подруг\w*|жен[аы]|муж\w*|мат[ьи]|отец|отц\w*|сын\w*|доч\w*|друг\w*|друзей|невѣст\w*|"
                       r"жених\w*|брат\w*|сестр\w*|кормилиц\w*|няня|слуг\w*|служанк\w*|наперсниц\w*|опекун\w*|"
                       r"приближенн\w*|свит\w*)", lk.lower().split()[0])
          and lk.lower().split()[1:] == sk.lower().split() and "," not in ld
          and not re.match(r"\w+-", ld)):
        grp_ = "B someone else's attendant/relative (relational word + the short name)"
    elif len(partners[sr]) > 1:
        grp_ = "D short form fits several different longer parts"
    else:
        grp_ = "A name or word +/- title/epithet, one longer part"
    A, B = cred[sr], cred[lr]
    ent_a = {(p, s, ci) for p, s, ci, _ in A}
    ent_b = {(p, s, ci) for p, s, ci, _ in B}
    both_entry = sorted(ent_a & ent_b)
    pa = {p for p, *_ in A}
    pb = {p for p, *_ in B}
    cross = sorted(p for p in pa & pb
                   if {s for q, s, *_ in A if q == p} != {s for q, s, *_ in B if q == p})
    if both_entry:
        ev = "AGAINST: one entry prints both"
    elif cross:
        ev = "FOR: same dancer, both forms in different seasons"
    else:
        ev = "NONE"
    rows.append(dict(group=grp_, evidence=ev, work=title, short=sd, long=ld, credits_short=len(A), credits_long=len(B),
                     dancers_both=len(pa & pb), entries_both=len(both_entry), candidate_id=cid))

with open(out, "w", encoding="utf-8", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0]))
    wr.writeheader()
    wr.writerows(sorted(rows, key=lambda r: (r["group"], r["evidence"], r["work"] or "", r["short"])))
print(f"pending descriptor pairs: {len(rows)}")
t = collections.Counter((r["group"], r["evidence"].split(":")[0]) for r in rows)
for g in sorted({r["group"] for r in rows}):
    print(f"  {g}: " + ", ".join(f"{e} {t[(g, e)]}" for e in ("FOR", "AGAINST", "NONE")) +
          f"  (total {sum(v for (gg, _), v in t.items() if gg == g)})")
