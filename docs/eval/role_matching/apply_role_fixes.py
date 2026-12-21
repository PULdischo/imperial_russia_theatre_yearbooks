"""Apply the settled role-tally readings (docs/eval/role_matching/role_tally_settled_2026-12-21.csv, RG 2026-12-21) to a raw dir.
Items are regenerated exactly as second_read/build.py (and build_notes.py for the notes lists) made them, so each settled item
maps to one token span of our credit_summary_text; every regenerated item must match the stored key text or we stop.
winner ours/scope: no change; blind: span -> blind text; printed: span -> printed text; reread: passage from the reader.
Credits: named_work rows are rebuilt from the corrected text when rolepass.parse() reproduces the OLD credits exactly;
otherwise old->new word substitutions are made inside label/role_name and the entry is listed for a look.
Usage: apply_role_fixes.py RAW_DIR LOG"""
import json, re, csv, sys, difflib, pathlib, collections
sys.path.insert(0, "outputs/role_scan_read_2026-12-21")
from rolepass import parse
W = pathlib.Path("outputs/role_scan_read_2026-12-21"); S = W / "second_read"
src = pathlib.Path("outputs/full_run/raw"); dst = pathlib.Path(sys.argv[1]); LOG = open(sys.argv[2], "w")
def clean(t): t = re.sub(r"\s*[—–-]{1,2}\s*(?=\d)", "—", t or ""); return re.sub(r"\s+", " ", t).strip()
def toks(t): return re.findall(r"[\w'’\[\]?]+|[^\w\s]", t)
def tokspans(t): return [m.span() for m in re.finditer(r"[\w'’\[\]?]+|[^\w\s]", t)]
def join(ts): return re.sub(r" ?([—-]) ?", r"\1", re.sub(r" ([,.;:)!?])", r"\1", re.sub(r"\( ", "(", " ".join(ts))))
def clean_map(s):
    """clean(s) plus, for each output char, the (start, end) span in s it came from."""
    units = []; i = 0
    for m in re.finditer(r"\s*[—–-]{1,2}\s*(?=\d)", s):
        units += [(ch, k, k + 1) for k, ch in enumerate(s[i:m.start()], start=i)]; units.append(("—", m.start(), m.end())); i = m.end()
    units += [(ch, k, k + 1) for k, ch in enumerate(s[i:], start=i)]
    out = []
    for u in units:
        if u[0].isspace():
            if out and out[-1][0] == " ": out[-1] = (" ", out[-1][1], u[2])
            else: out.append((" ", u[1], u[2]))
        else: out.append(u)
    while out and out[0][0] == " ": out.pop(0)
    while out and out[-1][0] == " ": out.pop()
    return "".join(u[0] for u in out), [(u[1], u[2]) for u in out]
def itn_start(t):
    i = t.find("числ")
    if i < 0: return None
    j = t.rfind("Въ", 0, i); j = j if j >= 0 else t.rfind("въ", 0, i)
    return j if j >= 0 else i
settled = {r["item_id"]: r for r in csv.DictReader(open(S / "settled.csv", encoding="utf-8"))}
notes_set = {r["item_id"]: r for r in csv.DictReader(open(S / "settled_notes.csv", encoding="utf-8"))} if (S / "settled_notes.csv").exists() else {}
items = json.load(open(S / "key/all_items.json"))
# ---- regenerate the main items with spans (same loop as build.py) ----
gen = []; edits = collections.defaultdict(list); rereads = {}
for f in sorted((W / "reads").glob("*.json")):
    pid = f.stem; ents = json.load(open(src / f"{pid}.raw.json"))["entries"]
    for b in json.load(open(f)):
        hits = [k for k, e in enumerate(ents) if e.get("list_number") == b.get("list_number") and e.get("family_name") == b.get("family_name")]
        if len(hits) != 1: continue
        k = hits[0]; e = ents[k]; cst = e.get("credit_summary_text") or ""
        roles = [c for c in (e.get("credits") or []) if c.get("credit_type") == "named_work"]
        t_itn, t_rl = (lambda t: clean(t[itn_start(t):]) if itn_start(t) is not None else "")(b.get("in_that_number_text") or ""), clean(b.get("role_list_text"))
        if t_rl:
            base = itn_start(cst) if "числ" in cst else 0; theirs = t_rl
        elif roles and not t_itn:
            if "(" not in (b.get("notes") or ""): gen.append(("reread", pid, k, None)); 
            continue
        else:
            base = itn_start(cst); theirs = t_itn
        sub = cst[base:] if base is not None else ""
        ours, cmap = clean_map(sub)
        assert ours == (clean(sub)), (pid, k)
        if ours == theirs: continue
        a, c = toks(ours), toks(theirs); sa, sc = tokspans(ours), tokspans(theirs)
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, c, autojunk=False).get_opcodes():
            if op == "equal": continue
            gen.append((op, pid, k, dict(i1=i1, i2=i2, j1=j1, j2=j2, ours=ours, theirs=theirs, sa=sa, sc=sc, cmap=cmap,
                                          base=base or 0, cst=cst, oj=join(a[i1:i2]), bj=join(c[j1:j2]))))
assert len(gen) == len(items), (len(gen), len(items))
for (op, pid, k, d), it in zip(gen, items):
    assert it["page_id"] == pid, (it, pid)
    if op == "reread": assert it["tier"] == "reread"; rereads[(pid, k)] = it["item_id"]; continue
    assert (it["ours"], it["blind"]) == (d["oj"], d["bj"]), (it["item_id"], it["ours"], d["oj"], it["blind"], d["bj"])
    edits[(pid, k)].append((it["item_id"], op, d))
# ---- notes-list items (build_notes.py) ----
if notes_set:
    nkey = json.load(open(S / "key/variant_key_notes.json"))
    R = [r for r in csv.DictReader(open(W / "diff_all2.csv")) if r["op"] == "ROLE_LIST_IN_NOTES"]
    n = 0
    for r in R:
        qs = re.findall(r"«([^«»]*\([^«»]*)»", r["reader_notes"])
        if not qs: continue
        ents = json.load(open(src / f"{r['page_id']}.raw.json"))["entries"]
        ks = [k for k, e in enumerate(ents) if e.get("list_number") == r["list_number"] and e.get("family_name") == r["family_name"]]; assert len(ks) == 1
        k = ks[0]; cst = ents[k]["credit_summary_text"]; ours, cmap = clean_map(cst); theirs = clean(max(qs, key=len))
        a, c = toks(ours), toks(theirs)
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, c, autojunk=False).get_opcodes():
            if op == "equal" or "Оставил" in " ".join(a[i1:i2]): continue
            iid = f"n{n:03d}"; n += 1; assert nkey[iid]["ours"] == join(a[i1:i2]) and nkey[iid]["blind"] == join(c[j1:j2]), iid
            edits[(r["page_id"], k)].append((iid, op, dict(i1=i1, i2=i2, j1=j1, j2=j2, ours=ours, theirs=theirs, sa=tokspans(ours), sc=tokspans(theirs), cmap=cmap, base=0, cst=cst)))
    # Кувакина Рамизы
    iid = f"n{n:03d}"; ents = json.load(open(src / "balletartists_1895-96_MSK_p002.raw.json"))["entries"]
    k = [k for k, e in enumerate(ents) if e["family_name"] == "Кувакина"][0]; cst = ents[k]["credit_summary_text"]; ours, cmap = clean_map(cst)
    a = toks(ours); i = a.index("Рамизы"); c = list(a); c[i] = "Рамизъ"; theirs = ours.replace("Рамизы", "Рамизъ")
    edits[("balletartists_1895-96_MSK_p002", k)].append((iid, "replace", dict(i1=i, i2=i + 1, j1=i, j2=i + 1, ours=ours, theirs=theirs, sa=tokspans(ours), sc=tokspans(theirs), cmap=cmap, base=0, cst=cst)))
def winner(iid):
    r = settled.get(iid) or notes_set.get(iid); return r["winner"], r["printed"]
# ---- compute new texts ----
stat = collections.Counter(); newtext = {}; subs = collections.defaultdict(list)
for key, lst in edits.items():
    pid, k = key; cst = lst[0][2]["cst"]; out = cst; changes = []
    for iid, op, d in lst:
        w, p = winner(iid); stat[w] += 1
        if w in ("ours", "scope"): continue
        assert w in ("blind", "printed"), (iid, w)
        sa, sc, cm, B = d["sa"], d["sc"], d["cmap"], d["base"]
        o = lambda pos: cm[pos][0] + B           # cleaned-ours char -> original char start
        oe = lambda pos: cm[pos][1] + B          # ... -> original char end
        i1, i2, j1, j2 = d["i1"], d["i2"], d["j1"], d["j2"]
        if w == "printed": rep = p
        else: rep = d["theirs"][sc[j1][0]:sc[j2 - 1][1]] if j2 > j1 else ""
        if op == "replace" or (w == "printed" and i2 > i1):
            s, e = o(sa[i1][0]), oe(sa[i2 - 1][1] - 1); old = cst[s:e]
        elif i2 > i1:   # delete just the span; spacing is tidied after
            s, e = o(sa[i1][0]), oe(sa[i2 - 1][1] - 1); old = cst[s:e]; rep = ""
        else:           # insert after token i1-1, carrying the blind text's own spacing
            if i1 > 0: s = e = oe(sa[i1 - 1][1] - 1); lead = d["theirs"][sc[j1 - 1][1]:sc[j1][0]] if j1 > 0 else " "
            else: s = e = (o(sa[0][0]) if sa else len(cst)); lead = ""; rep = rep + " " if sa else rep
            if w == "blind": rep = lead + rep
            elif rep and not rep[0] in ",.;:)": rep = lead + rep
            if not sa: s = e = len(cst.rstrip()); rep = (" " if cst.strip() else "") + rep.strip()
            old = ""
        changes.append((s, e, rep, iid, old))
    for s, e, rep, iid, old in sorted(changes, key=lambda x: (x[0], x[1]), reverse=True):
        out = out[:s] + rep + out[e:]
        if rep == "" and 0 < s < len(out):   # tidy the gap a deletion leaves
            if out[s - 1] == " " and (out[s] == " " or out[s] in ",.;:)"): out = out[:s - 1] + out[s:]
    if out != cst: newtext[key] = (cst, out, [c[3] for c in changes]); subs[key] = [(c[4], c[2]) for c in changes]
for key, iid in rereads.items():
    w, p = winner(iid); assert w == "printed"; pid, k = key
    newtext[key] = ("<reread>", p, [iid])
# ---- hand decisions (checked by Claude on the scans, 2026-12-21) ----
DROP_NAMED = {("balletartists_1900-01_SP_p007", 0)}                       # Ивановъ 1-й: prints totals only
DROP_ALL = {("theaterschoolstaff_1905-06_p004", 25), ("theaterschoolstaff_1905-06_p004", 30)}   # Айдаровъ, Каменевъ: no tallies
for key in DROP_ALL:
    if key not in newtext:
        d0 = json.load(open(src / f"{key[0]}.raw.json"))["entries"][key[1]]; newtext[key] = (d0.get("credit_summary_text") or "", d0.get("credit_summary_text") or "", ["drop"])
# entries whose old credits were already off the text; parse() of the corrected text is clean for these (checked one by one)
USE_PARSE = {("balletartists_1896-97_MSK_p004", 17), ("balletartists_1896-97_SP_p002", 15), ("balletartists_1898-99_SP_p008", 3),
             ("balletartists_1903-04_SP_p001", 18), ("balletartists_1905-06_MSK_p007", 6), ("balletartists_1905-06_SP_p007", 10),
             ("balletartists_1906-07_SP_p006", 3), ("balletartists_1908-09_SP_p008", 0), ("balletartists_1908-09_SP_p008", 1),
             ("balletartists_1908-09_SP_p008", 2), ("balletartists_1908-09_SP_p008", 4), ("balletartists_1908-09_SP_p008", 5)}
# ---- write ----
pages = collections.defaultdict(dict)
for (pid, k), v in newtext.items(): pages[pid][k] = v
dst.mkdir(parents=True, exist_ok=True); credit_stat = collections.Counter(); look = []
for pid, ch in sorted(pages.items()):
    pf = src / f"{pid}.raw.json"; orig = pf.read_bytes(); d = json.loads(orig)
    for k, (old, new, iids) in sorted(ch.items()):
        e = d["entries"][k]; cst = e.get("credit_summary_text") or ""
        old_nw = [c for c in e.get("credits") or [] if c["credit_type"] == "named_work"]
        old_tr = [(c["label"], c.get("role_name") or "", c.get("count")) for c in old_nw]
        if old == cst and iids == ["drop"]: pass
        elif old == "<reread>":
            new = (cst.rstrip() + " " + new).strip() if new and new not in cst else cst
        e["credit_summary_text"] = new
        trusted = parse(cst) == old_tr
        if trusted:
            nt = parse(new)
            built = [{"credit_type": "named_work", "label": t, "role_name": r or None, "count": (int(n) if n is not None and n == int(n) else n)} for t, r, n in nt]
            credit_stat["rebuilt"] += 1
        else:
            built = []
            for c in old_nw:
                c = dict(c)
                for o_, r_ in subs.get((pid, k), []):
                    if o_ and re.fullmatch(r"[\w\-]+(?: [\w\-]+)*", o_) and r_ and re.fullmatch(r"[\w\-]+(?: [\w\-]+)*", r_):
                        for fld in ("label", "role_name"):
                            if c.get(fld): c[fld] = re.sub(r"(?<!\w)" + re.escape(o_) + r"(?!\w)", r_, c[fld])
                built.append(c)
            pn = {(a, b): n for a, b, n in parse(new)}
            for c in built:   # counts follow the corrected text where the (work, role) pair is found there
                n = pn.get((c["label"], c.get("role_name") or ""))
                if n is not None and c.get("count") != n: c["count"] = int(n) if n == int(n) else n
            if (pid, k) in USE_PARSE:
                built = [{"credit_type": "named_work", "label": t, "role_name": r or None, "count": (int(n) if n is not None and n == int(n) else n)} for t, r, n in parse(new)]
            if (pid, k) in DROP_NAMED or (pid, k) in DROP_ALL: built = []
            credit_stat["substituted"] += 1; look.append((pid, k, e["family_name"]))
        if old == "<reread>" and not new.strip(): pass
        # keep category_totals rows in place; named_work rows go where the first one was (or at the end)
        cr = e.get("credits") or []; first = next((i for i, c in enumerate(cr) if c["credit_type"] == "named_work"), len(cr))
        rest = [] if (pid, k) in DROP_ALL else [c for c in cr if c["credit_type"] != "named_work"]
        e["credits"] = rest[:first] + built + rest[first:]
        LOG.write(f"{pid}\te{k}\t{e['family_name']}\t{','.join(iids)}\t{'rebuilt' if trusted else 'SUBST'}\n  OLD: {cst}\n  NEW: {new}\n  CR-: {old_tr}\n  CR+: {[(c['label'], c.get('role_name') or '', c.get('count')) for c in built]}\n")
    txt = orig.decode("utf-8"); indent = 2 if txt.startswith("{\n  ") else None
    o = json.dumps(d, ensure_ascii=False, indent=indent) + ("\n" if txt.endswith("\n") else "")
    (dst / f"{pid}.raw.json").write_bytes(o.encode("utf-8"))
print("winners:", dict(stat)); print("entries changed:", len(newtext), "pages:", len(pages)); print("credits:", dict(credit_stat))
print("look at:", len(look))
