"""Curation keys for the final-stop convention (RG 2027-01-02; apply_final_stop_convention_2027-01-02.py).

Renames every curation KEY field whose value is a genre-less title that the apply script strips (old printed form with
its final «.»/«·» -> the stored form without it). Free-text basis/note columns are left as written. Where the stop-less
key already has its own row (e.g. both «Трагедія о Гамлетѣ, принцѣ Датскомъ.» and «…Датскомъ» in the aliases), the
stop-ended row is dropped rather than duplicated. Each line keeps its own ending (the files mix CRLF and LF); untouched lines are byte-identical.
Usage: update_curation_final_stop_2027-01-02.py <apply-script dry-run output> [--write]
"""
import csv, io, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
KEYS = {
    "pipeline/entity_curation/work_excerpt_links.csv": ["excerpt_title", "parent_title"],
    "pipeline/entity_curation/work_title_aliases.csv": ["printed_title", "match_as_title"],
    "pipeline/entity_curation/research_performance_genre.csv": ["verbatim_title"],
    "pipeline/entity_curation/curated_parent_works.csv": ["title"],
    "pipeline/research_corrections/performance_work_overrides.csv": ["verbatim_title", "research_work_title"],
    "pipeline/research_corrections/art_form_by_performance.csv": ["performance_title"],
    "pipeline/research_corrections/supplied_performances.csv": ["work_title"],
    "pipeline/research_corrections/same_title_works.csv": None,
    "pipeline/research_corrections/art_form_by_title.csv": None,
    "pipeline/entity_curation/work_artform_overrides.csv": None,
}
CODE = [("pipeline/build_research_model.py", s) for s in
        ['"Кантата."', '"Concert-Abtheilung."', '"Музыкально-литературный вечеръ съ живыми картинами."',
         '"Концертное отдѣленіе изъ сочиненій А. Львова."']]

old2new = {}
for line in open(sys.argv[1], encoding="utf-8"):
    m = re.search(r"«(.*)» -> «(.*)»$", line.rstrip("\n"))
    if m: old2new[m.group(1)] = m.group(2)
write = "--write" in sys.argv
for rel, cols in KEYS.items():
    p = ROOT / rel; raw = p.read_bytes().decode("utf-8")
    lines = raw.split("\n"); hdr = next(csv.reader([lines[0].rstrip("\r")]))
    cols = cols or [c for c in hdr if "title" in c]
    idx = [hdr.index(c) for c in cols if c in hdr]
    # duplicate test: every column but free text (aliases: the printed title alone is the key)
    kidx = [hdr.index("printed_title")] if "printed_title" in hdr else [i for i, c in enumerate(hdr) if c not in ("basis", "note", "source", "bill")]
    existing = set()
    for ln in lines[1:]:
        if not ln: continue
        r = next(csv.reader([ln.rstrip("\r")])); existing.add(tuple(r[i] if i < len(r) else "" for i in kidx))
    out, ch = [lines[0]], 0
    for ln in lines[1:]:
        if not ln: out.append(ln); continue
        cr = "\r" if ln.endswith("\r") else ""; r = next(csv.reader([ln.rstrip("\r")]))
        hit = [i for i in idx if i < len(r) and r[i] in old2new]
        if not hit: out.append(ln); continue
        for i in hit: r[i] = old2new[r[i]]
        key = tuple(r[i] if i < len(r) else "" for i in kidx)
        if key in existing:
            print(f"{rel}: DROP duplicate of stop-less row: {ln[:140]}"); ch += 1; continue
        buf = io.StringIO(); csv.writer(buf, lineterminator="").writerow(r); new = buf.getvalue()
        print(f"{rel}: {[hdr[i] for i in hit]} -> {[r[i] for i in hit]}"); out.append(new + cr); ch += 1
    if ch and write: p.write_bytes("\n".join(out).encode("utf-8"))
for rel, s in CODE:
    p = ROOT / rel; t = p.read_text(encoding="utf-8"); assert t.count(s) == 1, (rel, s)
    t = t.replace(s, s[:-2] + '"'); print(f"{rel}: {s} -> {s[:-2]}\"")
    if write: p.write_text(t, encoding="utf-8")
print("WROTE" if write else "DRY RUN")
