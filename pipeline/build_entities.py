"""Stage 5d: build the `entities` schema -- the resolved, deduplicated
research layer described in docs/research_dataset.md. A third schema
alongside `raw` and `analysis`, additive only, never touching either.

Entities are built incrementally, one function per entity type, in
increasing order of difficulty (see docs/research_dataset.md): theater
(hand-seeded, ~solved already by analysis.event_entry's
theater_canonical), work (canonicalized title+genre), person (staged,
confidence-scored matching -- the hard one, built last and separately).

Usage:
    python pipeline/build_entities.py --db outputs/full_run/imperial_theaters.duckdb
"""
from __future__ import annotations

import argparse
import re
import unicodedata
import uuid
from collections import Counter, defaultdict
from pathlib import Path

import duckdb

# Fixed namespace for this project's deterministic (uuid5) entity IDs --
# Theater and Work only (see docs/research_dataset.md's "two UUID
# strategies" section for why Person can't use this approach).
NAMESPACE = uuid.UUID("c6f6b1a0-6b1a-4b1a-9b1a-6b1a4b1a9b1a")

# (canonical_name, city, active_from_season) -- matches the theater_roster
# logic already in build_duckdb.py's completeness reconciliation. Hand-
# seeded, not inferred: a fixed 6-row table, same reasoning as
# THEATER_CITY in schemas/repertoire.py.
THEATERS = [
    ("Маріинскій", "SP", None),
    ("Александринскій", "SP", None),
    ("Михайловскій", "SP", None),
    ("Большой", "Moscow", None),
    ("Малый", "Moscow", None),
    ("Новый", "Moscow", "1898-99"),
]


def build_theater(con: duckdb.DuckDBPyConnection) -> None:
    rows = [
        (str(uuid.uuid5(NAMESPACE, f"theater:{name}")), name, city, active_from)
        for name, city, active_from in THEATERS
    ]
    con.execute("""
        CREATE OR REPLACE TABLE entities.theater (
            theater_id UUID PRIMARY KEY,
            canonical_name VARCHAR,
            city VARCHAR,
            active_from_season VARCHAR
        )
    """)
    con.executemany("INSERT INTO entities.theater VALUES (?, ?, ?, ?)", rows)
    print(f"entities.theater: {len(rows)} rows (hand-seeded)")

    # Sanity check: every theater_canonical value in analysis.event_entry
    # should resolve to exactly one entities.theater row. If this ever prints
    # a mismatch, the corpus has introduced a venue THEATERS doesn't know
    # about yet (e.g. a 7th theater in a later season) and this table needs
    # a manual update, not a code fix.
    unmatched = con.execute("""
        SELECT DISTINCT a.theater_canonical
        FROM analysis.event_entry a
        LEFT JOIN entities.theater t ON t.canonical_name = a.theater_canonical
        WHERE a.theater_canonical IS NOT NULL AND t.theater_id IS NULL
    """).fetchall()
    if unmatched:
        print(f"  WARNING: {len(unmatched)} theater_canonical value(s) with no entities.theater match: "
              f"{[u[0] for u in unmatched]}")
    else:
        print("  all theater_canonical values resolve to an entities.theater row")


_TRIM_PUNCT = " .,;:!?\"«»"
# Folding pre-reform vowel variants for MATCHING only -- canonical_title
# still stores a real verbatim spelling (the most common one seen), never
# a modernized form. Same principle as theater_canonical.
_VOWEL_FOLD = {"ѣ": "е", "і": "и", "ѳ": "ф"}  # ѣ->е, і->и, ѳ->ф


def _title_key(title: str) -> str:
    t = title.strip(_TRIM_PUNCT)
    t = re.sub(r"\s+", " ", t).lower()
    for old, new in _VOWEL_FOLD.items():
        t = t.replace(old, new)
    return t


# docs/work_normalization.md Problem #1, confirmed against the real data:
# 787 of 5,248 work rows had the genre abbreviation printed a second time,
# comma-appended to the title itself ("Жизнь за Царя, оп."), splitting a
# clean title from its own genre-suffixed printing into two "different"
# works. Stripped for the MATCHING key only -- canonical_title still
# displays the most common real printed variant, suffix or not.
_GENRE_SUFFIX_RE = re.compile(r",\s*[а-яА-Я\-]{1,10}\.?\s*$")


def _is_latin(ch: str) -> bool:
    return "LATIN" in unicodedata.name(ch, "")


def _deaccent_latin_only(s: str) -> str:
    """Strip combining marks from Latin letters; leave Cyrillic composed.

    A blanket NFD+strip would decompose Cyrillic й into и + breve and throw
    the breve away, quietly merging "Маіорша" with "Майорша". Only the
    Latin side of this corpus has the accent-inconsistency problem.
    """
    out = []
    for ch in s:
        d = unicodedata.normalize("NFD", ch)
        if len(d) > 1 and _is_latin(d[0]):
            out.append(d[0])
        else:
            out.append(ch)
    return "".join(out)


def _match_key(title_key: str) -> str:
    """Grouping key for works (RG, 2026-10-05; docs/work_normalization.md,
    "Consolidation"): the title key with ё folded to е and every non-letter,
    non-digit character removed, so spacing, hyphen/dash and internal
    punctuation variants of one printed title ("Изъ-за мышенка" / "Изъ за
    мышенка", "Правда—хорошо" / "Правда хорошо", "Chez l'Avocat" / "Chez
    l’Avocat") group together. Matching only: canonical_title stays the most
    common verbatim printing, and work_id is still derived from that
    printing's _title_key (below), so works that don't merge keep their id.

    Also folded, added 2026-10-10 after 15 same-art-form title collisions
    surfaced in research.work:

    * **ъ and ь are dropped.** They split one play into two works over a
      single slip -- "Уголокъ"/"Уголок Москвы", "Бояринъ"/"Боярин
      Нечай-Ногаевъ", "Надо разводиться"/"разводится", "Кто любить"/"Кто
      любитъ миръ". All 11 groups this merges were checked by eye and every
      one is a single play. The raw and entities layers still carry each
      printing verbatim; this is identity only.
    * **Latin diacritics are stripped, Cyrillic is left alone.** The French
      repertoire is printed inconsistently accented -- "Le Bésigue"/"Le
      Besigue", "L'étrangère"/"L'Etrangère", "Frèle"/"Frêle et forte", 20
      groups. Restricted to Latin on purpose: a blanket NFD fold also turns
      Cyrillic й into и (via its combining breve), which would silently
      merge "Маіорша"/"Майорша" and "не идетъ"/"нейдетъ". Those may well be
      the same works, but that is a judgment call about Russian spelling,
      not an accent, and it is not this function's to make."""
    k = re.sub(r"[\W_]+", "", title_key.replace("ё", "е"))
    return _deaccent_latin_only(k.replace("ъ", "").replace("ь", ""))


# Compound genre suffixes (RG, 2026-10-05): ", ком.-вод.", ", драмат. легенда.",
# ", соверш. невѣроятное событіе". The first word must end in "." and every word is
# lower-case, so a fused second title is never stripped as a "genre"
# ("…, ком. Тяжба", "…, прологъ. Псковитянка"). Matching key only: the printed
# title and genre stay verbatim on every performance.
_COMPOUND_GENRE_SUFFIX_RE = re.compile(
    r",\s*[а-яѣі]{1,10}\.(?:\s?[-—]?\s?[а-яѣіё]{1,12}\.?){1,2}\s*$")
#: Printed genre words, lowercased and de-dotted, loaded from the data by
#: load_printed_genres(). Until it is called, the suffix stripper falls back
#: to requiring a trailing period, which is the conservative reading.
_PRINTED_GENRES: set[str] = set()


def load_printed_genres(con) -> None:
    """Populate the genre vocabulary the suffix stripper consults.

    _GENRE_SUFFIX_RE matches ANY short comma-tailed Cyrillic token, which is
    right for "Жизнь за Царя, оп." and wrong for "Ирининская, община" and
    "Принцесса, Греза" -- there the comma is a transcription slip inside a
    real two-word title, and stripping it split each play into two works
    (found 2026-10-10). Checking the token against the genres the corpus
    actually prints separates the two cleanly: прологъ, пьеса and оперетта
    are printed genres, община and Греза are not.
    """
    global _PRINTED_GENRES
    # Read from raw, not entities.work: raw is always present (entities.work
    # is the PREVIOUS run's output and is absent on a first build) and it is
    # the actual printed-genre source.
    _PRINTED_GENRES = {
        (g or "").strip().rstrip(".").lower()
        for (g,) in con.execute(
            "SELECT DISTINCT genre FROM raw.event_entry_performance").fetchall()
        if g and len(g.strip()) <= 12
    }


def _suffix_is_genre(m: re.Match) -> bool:
    tok = m.group(0).lstrip(",").strip()
    return tok.endswith(".") or tok.rstrip(".").lower() in _PRINTED_GENRES


def _strip_genre_suffix(title: str) -> str:
    t = title
    m = _GENRE_SUFFIX_RE.search(t)
    if m and _suffix_is_genre(m):
        t = t[:m.start()].strip()
    m = _COMPOUND_GENRE_SUFFIX_RE.search(t)
    if m:
        t = t[:m.start()].strip()
    return t.strip()


def _fold_genre(genre: str | None) -> str | None:
    # docs/work_normalization.md Problem #5: case + trailing-period only --
    # deliberately never folds across language (com./ком. stay apart, a
    # real language-of-performance fact, not noise). Returns None for
    # blank, so blank-vs-filled is handled as "no signal" rather than as
    # its own distinct genre value.
    if not genre:
        return None
    g = re.sub(r"\s+", " ", genre.strip()).rstrip(".")
    return g.lower() or None

# Work consolidation step 3 (RG, 2026-10-05; docs/work_normalization.md,
# "Consolidation"): spellings of the SAME genre word in the SAME language --
# abbreviation, inflection, a print/transcription slip -- count as one genre
# for work IDENTITY only. Printed genres stay verbatim everywhere; different
# genre words (ком. vs вод., бал. vs бал.-феерія) and different languages
# (ком. vs com.) are NOT folded here. Each list's first element is the
# canonical key (the most common printing). Ambiguous bare abbreviations
# ("p", "v", "драмат", "к.-м") are deliberately left out.
_GENRE_SYNONYM_GROUPS = [
    # Russian
    ["оп", "опер", "опера", "оп,", "он", "оц"],  # «он.»: н for п, «Гугеноты» 4 Feb 1901 Мар. morning (full re-read audit 2026-12-29); «оц.»: ц for п, «Евгеній Онѣгинъ» 5 Dec 1901 Большой (2026-12-30)
    ["ком", "комедія", "ком,", "ксм"],
    ["др", "драма", "драм", "дг"],  # «дг.»: г for р, «Борьба за престолъ» 19 Feb 1907 Малый (full re-read audit 2026-12-30)
    ["тр", "траг"],
    ["ш", "шут", "шутка"],
    ["сц", "сцены", "сцена"],
    ["карт", "картины", "eартина"],  # «Eартина.»: Latin E for к, «Шутники» 30 Jan 1901 Малый (RG 2026-12-29: "Clearly a misprint")
    ["фарсъ", "фарс", "ф"],
    ["оперетта", "оперет", "оперетка"],
    ["эт", "этюдъ", "этюд", "этюдь"],
    ["хр", "хроника", "хрон"],
    ["эп", "эпизодъ", "эпизоды", "эп,"],
    ["ком.-вод", "ком-вод"],
    ["ком.-шут", "ком.-шутка", "ком.-ш", "ком. шутка"],
    ["представленіе", "предст", "представл"],
    ["весенняя сказка", "вес. сказка"],
    ["фант. сказка", "фантаст. сказка", "фант. сказва"],  # «сказва.»: в for к, «Разрывъ-трава» 14 Nov 1901 Новый (full re-read audit 2026-12-30)
    ["лир. сказка", "лир. ск", "лирич. сказка"],
    ["драм. поэма", "драмат. поэма", "др. поэма", "драматич. поэма"],
    ["др. хрон", "драмат. хроника", "драматич. хроника", "драм.-хрон", "драм. хрон", "др. хр", "драм. хроника", "др.-хрон"],
    ["драмат. легенда", "драм. легенда", "драм. лег", "др. легенда"],
    ["др. эт", "драм. эт", "драмат. этюдъ", "др. этюдъ", "драм. этюдъ", "др этюдъ", "др. этюд", "драм. втюдъ"],
    ["др. сц", "драм. сц", "драмат. сц", "др.-сц"],
    ["историч. ком", "истор. ком", "историческая ком"],
    ["ист. пьеса", "истор. пьеса", "историч. пьеса"],
    ["семейная др", "семейная драма"],
    ["опера-вод", "оп.-вод"],
    ["опера-былина", "оп.-былина"],
    ["шут.-оперет", "шут.-оперетта"],
    ["бал.-феерія", "бал.-феерия", "бал. феерія"],
    ["возм. случай", "возм. случаи", "возможный случай"],
    ["лѣтн. сц", "лѣтняя сцена", "лѣт. сц"],
    ["драмат. миніатюра", "драмат. миніат"],
    ["драм. стих", "драмат. стихотв", "др. стихотв", "др. стих"],
    ["карт.-вод", "карт.-водев"],
    ["нар. пьеса", "народн. пьеса", "народ. п"],
    ["тетрал", "тетр"],
    ["соверш. невѣроят. событіе", "соверш. невѣроят. соб", "соверш. невѣроятное событіе",
     "совершен. нев. событіе", "соверш. нев. событие", "соверш. невѣр. событие"],
    ["пьеса", "цьеса"],
    # French
    ["com", "comedie"],
    ["com. nouv", "com.-nouv", "com. n", "com, nouv"],
    ["pièce nouv", "pièce-nouv"],
    ["vaud", "vaudeville", "vand"],
    ["vaud. nouv", "vaud nouv", "vaud. n"],
    ["proverbe", "prov", "provere"],
    ["opéra-comique", "opera-comique", "opéra-com"],
    ["opéra-bouffe", "opéra, bouffe"],
    # Cross-language, ballet only (RG, 2026-10-10): a ballet has no language of
    # performance, so the French billing "ballet" is the same genre as "бал.".
    # (Plays keep the ком./com. split: there the script marks the troupe's language.)
    # One printing in the corpus: "Les élèves de Dupré, ballet" (Михайловскій, 2 March 1901).
    ["бал", "ballet"],
    # German
    ["lustsp", "lustspiel", "lust", "lustp", "lustpiel", "lusispiel"],
    ["schausp", "schauspiel"],
    ["schwank", "schw", "schwauk", "sewank"],
    ["komödie", "comödie", "gomödie", "kom"],
    ["volksstück", "volksst"],
    ["trauersp", "trauerspiel"],
    ["dram. gedicht", "dr. gedicht", "dram. ged"],
    ["dramat. plauder", "plauderei", "prauderei", "dramat. plauderei"],
]
_GENRE_CANON = {v: grp[0] for grp in _GENRE_SYNONYM_GROUPS for v in grp}


def _work_art_form(canon: str | None) -> str | None:
    """Art form of a canonical genre key (step 4, RG 2026-10-05: works of
    different art forms are different works; similar genres are the same work).
    opera / operetta / ballet / other (divertissement, concert) / spoken (every
    play genre: comedy, drama, tragedy, vaudeville, scenes, tale, Lustspiel, ...).
    "опер." is ambiguous between опера and оперетта in this print; it stays
    with opera here (step 3's grouping) pending RG's call (group C)."""
    if not canon:
        return None
    if re.match(r"(оперет|шут\.-оперет|оп\.-вод|опера-вод|operet|opérette|operette)", canon):
        return "operetta"
    if re.match(r"(оп\b|оп\.|опера|опер\b|оп,|op\b|op\.|oper|opéra|opera)", canon):
        return "opera"
    # Qualified opera genres (2026-10-06, the opera twin of the ballet rule below):
    # "лир. оп.", "лирич. оп.", "романт. оп." are opera. "комич. оп." is NOT caught
    # (Корневильскіе колокола is an operetta; left for RG).
    if re.match(r"(лир|лирич|романт)\.?\s*оп\b", canon):
        return "opera"
    if re.match(r"(бал|ballet|аллег\. бал|фант\. бал|хореограф|pantom|mimodrame|spiel ohne wort)", canon):
        return "ballet"
    # RG, 2026-10-06: a qualified ballet genre ("волш. бал.", "фантастич. бал.",
    # "анакреонтическій бал.", "комич. бал.") is ballet too -- the
    # word бал./балетъ anywhere in the genre, not only at its start. Without
    # this, 1910-11's printings split Конекъ-горбунокъ, Лебединое озеро,
    # Пробужденіе Флоры and Тщетная предосторожность into a ballet and a "play".
    # Comedy-ballets ("ком.-бал.") are deliberately NOT caught here: whether a
    # comédie-ballet is a play or a ballet is RG's open decision (research need:
    # drama with ballet/dancers), so they keep their previous classification.
    # Nor is "изъ бал." ("from the ballet"): an excerpt marker, curated as an
    # excerpt of its parent in work_excerpt_links.csv. (Its one 1907 printing
    # turned out to be a split cell, now «Очарованный лѣсъ, изъ бал. Корсаръ
    # (Le jardin animé)», 2026-10-30; the rule stays for any later «изъ бал.».)
    if re.search(r"(?<![а-яё])бал(?:\.|етъ|ет\b|\b)", canon) and not re.match(r"(ком\.?-бал|изъ\s)", canon):
        return "ballet"
    if re.match(r"(диверт|див\b|концерт)", canon):
        return "other"
    return "spoken"


def _identity_genre(raw_fold: str | None) -> str | None:
    """Work-identity key for a printed genre: art form + script. Language stays
    a separating fact (ком. vs com.), as _fold_genre() always intended."""
    canon = _canon_genre(raw_fold)
    if not canon:
        return None
    return f"{_work_art_form(canon)}|{_genre_script(canon)}"


def _canon_genre(fold: str | None) -> str | None:
    """Identity-level genre key: _fold_genre() output mapped through
    _GENRE_SYNONYM_GROUPS. Never displayed or stored as a genre."""
    return _GENRE_CANON.get(fold, fold) if fold else fold


_CYRILLIC_RE = re.compile(r"[а-яёіѣѳ]")
_LATIN_RE = re.compile(r"[a-z]")


def _genre_script(genre_fold: str) -> str:
    # Used only to flag work_genre_candidate rows that are ALREADY
    # correctly resolved (different script = different language = never
    # merged, by design) -- not a merging decision itself.
    has_cyr, has_lat = bool(_CYRILLIC_RE.search(genre_fold)), bool(_LATIN_RE.search(genre_fold))
    if has_cyr and not has_lat:
        return "cyrillic"
    if has_lat and not has_cyr:
        return "latin"
    return "mixed"


# docs/work_normalization.md Problem #3: on a multi-work bill, the
# extraction sometimes puts a *different* work's title from the same bill
# into the `genre` column of an adjacent row, rather than a real genre --
# worst (and, checked against several other high-variance titles, by far
# the dominant) case is "Гимнъ" (the anthem, a curtain-raiser), whose
# "genre" is one of these real work titles from the same bill 118 times.
# Hand-curated per the doc's own conclusion ("worth its own hand-curated
# fix rather than a general rule") -- a general "genre value that happens
# to also be a real title elsewhere" rule would risk flagging genuinely
# short, legitimate genre words too aggressively.
_GIMN_TITLE_KEY = "гимнъ"
_GIMN_CONTAMINATED_GENRE_FOLDS = {
    "новое дѣло", "евгеній онѣгинъ", "паяцы", "сверхъ комплекта",
    "ревизоръ", "старый закалъ", "жизнь за царя",
}

# docs/work_normalization.md Problem #4: an ordinal act/scene marker at
# the very START of the title means "this is an excerpt of a larger
# work," not a different work -- confirmed against the real data (178
# rows, 246 appearances) and deliberately anchored to the *start* of the
# string, since "карт." (a legitimate standalone genre, "tableau") appears
# throughout many genuinely-unrelated titles and a bare substring match
# produced false positives in an earlier pass. One "ordinal + marker" unit
# repeats up to twice, un-joined -- covers both "1-е и 2-е д." (one marker,
# two ordinals joined by "и") and "1-я карт. 4-го д." (two independent
# ordinal+marker pairs, scene-of-an-act, no "и" between them -- missed by
# an earlier version of this regex, confirmed via a real example that
# stayed unlinked because of it). A unit's first number is sometimes bare
# (no ordinal suffix) when paired with "и" before a second, suffixed
# number -- "1 и 2 карт." (found 2026-09-25, issue #87's excerpt-linking
# follow-up). A number can also be bare on its own, with no ordinal
# suffix and no "и" -- "2 карт. 1 д. бал. Лебединое озеро" (found
# 2026-09-26, issue #94's genre-field-excerpt follow-up: two consecutive
# bare-ordinal units, not joined by "и" at all). Tried last, after the
# more specific suffixed/"и"-joined forms, so it never swallows a number
# that's actually the start of one of those.
#
# A GROUP (one or two units back to back) can itself repeat up to 4 times,
# joined by an optional comma and/or "и" -- covers titles citing 3+
# separate act/scene references, e.g. "1-е д., 1-я карт. 2-го д. и 1-я
# карт. 4-го д. Аида" (also found 2026-09-25: the earlier 1-or-2-unit cap
# left a mangled leftover fragment, not the bare base title, as the
# extracted "base" for every title with 3+ references -- 11 titles were
# silently unlinkable for this reason alone before the fix).
#
# "[?]" can stand in for the number (2026-09-29, issue #115, per RG): the
# transcription's marker for a digit the scan can't show, e.g. a binding-fold
# line read as "[?]-е д. бал. Пахита". Brackets never occur in printed titles.
_ORDINAL_MARKER_UNIT = (
    r"(?:(?:\d+|\[\?\])-(?:й|е|я|го)\.?\s+(?:и\s+\d+-(?:й|е|я|го)\.?\s+)?"
    r"|\d+\s+и\s+\d+\s+"
    r"|\d+\s+)"
    r"(?:дд\.|д\.|дѣйств\w*|актъ|карт\.)\.?"
)
_ORDINAL_MARKER_GROUP = (
    _ORDINAL_MARKER_UNIT + r"(?:\s+" + _ORDINAL_MARKER_UNIT + r")?"
)
# The genre word between the act/scene marker and the base title is
# usually a short abbreviation ("ком.", "бал.", "оп."), but sometimes
# printed out in full, genitive case ("балета", "оперы", "драмы",
# "водевиля", "пьесы" -- "of the ballet/opera/drama/vaudeville/play"),
# with no trailing period to signal "this is an abbreviation" -- missed
# by the plain abbreviation pattern until 2026-09-25 (issue #87's
# follow-up), leaving the genre word stuck onto the front of `base`
# ("1-е д. балета Калькабрино" -> base wrongly "балета Калькабрино").
# Also sometimes prefixed with "изъ" ("from the ..."), harmless to strip.
_EXCERPT_GENRE_WORD = (
    r"[а-яА-ЯёЁ\-]{1,10}\.|оперы|балета|драмы|водевиля|пьесы|трагедіи|оперетты|комедіи"
)
# Maps a genitive-case genre word (matched by _EXCERPT_GENRE_WORD above)
# to the SAME abbreviation a parent work's own `canonical_genre` would
# use, purely so the excerpt-linking tiebreak below can compare them --
# never touches `_fold_genre` itself (that function's Problem #5 contract
# -- case + trailing-period only, no abbreviation normalization -- is
# relied on elsewhere and stays exactly as-is). Added 2026-09-25 (issue
# #87's follow-up): without this, "3-е д. балета Пахита" folds to
# "балета", which never equals a real work's own "бал." fold ("бал"),
# so an otherwise-resolvable single-candidate match was missed.
_GENITIVE_GENRE_TO_ABBREV = {
    "оперы": "оп.", "балета": "бал.", "драмы": "др.", "водевиля": "вод.",
    "трагедіи": "траг.", "оперетты": "оперет.", "комедіи": "ком.",
}
# 2026-09-26 (known_issues.md #93, 1908-09 volume): the marker may be
# followed by an em dash instead of a space/comma ("2-е д.—Лебединое
# озеро"), and plural "дд." ("3 и 4 дд. Мѣсяцъ въ деревнѣ") joins "д.".
_EXCERPT_PREFIX_RE = re.compile(
    r"^(?P<note>" + _ORDINAL_MARKER_GROUP
    + r"(?:\s*,?\s*(?:и\s+)?" + _ORDINAL_MARKER_GROUP + r"){0,3})\s*[,—]?\s*"
    r"(?:(?:изъ\s+)?(?P<genre>" + _EXCERPT_GENRE_WORD + r")\s+)?"
    r"(?P<base>.+)$"
)
# Same idea with the act/scene reference printed AFTER the base title --
# first seen in the 1908-09 volume (#93): "Послѣдняя жертва, 1, 2, 4 и
# 5 д. изъ комедіи", "Послѣдняя жертва, 1, 2, 4 и 5 дѣйствія изъ ком.",
# "Женитьба (1-е дѣйствіе)". Anchored to the END of the title and
# requires a number + act/scene marker, so a comma or parenthesis inside
# an ordinary title can't trigger it. Tried only when the prefix form
# doesn't match.
_EXCERPT_SUFFIX_RE = re.compile(
    r"^(?P<base>.+?)(?:\s*,\s*|\s+\()"
    r"(?P<note>\d+(?:-(?:й|е|я|го))?(?:\s*(?:,|и)\s*\d+(?:-(?:й|е|я|го))?)*\s*"
    r"(?:дд\.|д\.|дѣйств\w*|актъ|карт\.)"
    r"(?:\s+изъ\s+(?P<genre>" + _EXCERPT_GENRE_WORD + r"))?)\)?\.?$"
)


# Work consolidation step 2 (RG, 2026-10-05): a FALLBACK for excerpt titles the
# two regexes above miss -- multi-act lists ("1, 2 и 3 акты балета Корсаръ"),
# nested scene-of-act references ("1-я к. 3-го д. бал. Дочь фараона"), and
# section words ("Актъ бал. Фіаметта", "Прологъ балета Спящая красавица",
# "Сцена 3-го д. ком. Волки и овцы", "Танцы и группы изъ балета Талисманъ",
# "Grand pas изъ балета Корсаръ", "Le petit Duc (2-me acte)", "Уверт. и 3-е д. оп. Русланъ
# и Людмила", 1892-93 full re-read 2026-12-29). Leading tokens
# are stripped while they are excerpt vocabulary (numbers, act/scene words,
# section words, conjunctions, "изъ", a genre word); what remains is the base
# title. The caller links ONLY when that base matches an existing work's match
# key exactly, so a title that merely starts with such a word ("Изъ огня да въ
# полымя") can never be attached to a parent that doesn't exist.
_EXCERPT_LEAD_TOKEN_RE = re.compile(
    r"^(?:\d+(?:-?(?:й|е|я|го|ій|ая|ое|ый))?[,.]?"            # 1, 1-е, 3-го, 2,
    r"|и\d*|и|изъ|,|—|-"
    r"|е|я|й|го"  # an ordinal ending printed apart from its numeral: «1 е, 2-е и 3-е д. бал. Тщетная ...» (Большой 7 Dec 1903, full re-read audit 2026-12-30)
    r"|д\.?|дд\.|дѣйств\w*\.?|актъ|акта|акты|акт\.|к\.|карт\.?|картины|картина|картинъ"
    r"|сцена|сцены|сцену|сц\.|сцен\.|прологъ|прол\.|эпил\.|эпилогъ|увертюра|уверт\.|дуэтъ|дуэть"
    r"|танцы|группы|grand|pas|балъ|сюита"
    r"|бал\.|балета|оп\.|оперы|ком\.|комедіи|др\.|драмы|траг\.|тр\.|трагедіи|оперет\.|оперетты"
    r"|водевиля|пьесы)[,.]?$",
    re.IGNORECASE,
)
_EXCERPT_MARKER_WORD_RE = re.compile(
    r"(?:\bд\.|дд\.|дѣйств|акт|\bк\.|карт|сцен|\bсц\.|прол|эпил|увертюра|\bуверт\.|дуэт|танцы|\bpas\b|\bбалъ\b|сюита)",
    re.IGNORECASE,
)
_EXCERPT_FR_SUFFIX_RE = re.compile(r"^(?P<base>.+?)\s*\((?P<note>[^)]*\bacte\b[^)]*)\)\s*$", re.IGNORECASE)
_EXCERPT_GENRE_TOKENS = {"бал.": "бал.", "балета": "бал.", "оп.": "оп.", "оперы": "оп.", "ком.": "ком.",
                         "комедіи": "ком.", "др.": "др.", "драмы": "др.", "траг.": "траг.", "тр.": "траг.",
                         "трагедіи": "траг.", "оперет.": "оперет.", "оперетты": "оперет.", "водевиля": "вод."}


def _art_form(genre: str | None) -> str | None:
    """Coarse art form of a printed genre, for the step-2 fallback's single-candidate
    check only (RG: different art forms are different works). None = unknown."""
    g = (genre or "").lower()
    if not g:
        return None
    if g.startswith(("бал", "ballet")):
        return "ballet"
    if g.startswith(("оп", "оперет", "op")):
        return "opera"
    if g.startswith(("ком", "др", "траг", "тр", "вод", "ш", "сц", "карт", "пьес", "фарс", "com", "dr", "vaud", "pièce")):
        return "spoken"
    return None


def _excerpt_fallback(title: str):
    """(base, note, genre_word_or_None) for an excerpt title the main regexes
    miss, or None. Pure text: whether `base` is a real work is the caller's check."""
    m = _EXCERPT_FR_SUFFIX_RE.match(title)
    if m:
        return m.group("base").strip(), m.group("note").strip(), None
    tokens = re.findall(r"„[^“]*“|«[^»]*»|\S+", title.replace("—", " — "))
    i, genre = 0, None
    while i < len(tokens) - 1 and _EXCERPT_LEAD_TOKEN_RE.match(tokens[i]):
        if tokens[i].lower() == "балъ" and tokens[i + 1].lower() != "изъ":
            break  # "Балъ изъ бал. Пахита" is a section; "Балъ маскарадъ" is a title
        g = _EXCERPT_GENRE_TOKENS.get(tokens[i].lower().rstrip(","))
        genre = g or genre
        i += 1
    if i == 0:
        return None
    note = " ".join(tokens[:i]).strip(" ,—")
    if not _EXCERPT_MARKER_WORD_RE.search(note):
        return None  # e.g. "Изъ огня…": only "изъ" stripped, no act/scene word
    base = " ".join(tokens[i:]).strip(" .,„“«»")
    return (base, note, genre) if base else None


def build_work(con: duckdb.DuckDBPyConnection) -> None:
    load_printed_genres(con)
    # Previous run's links, for id continuity (below) and the crosswalk.
    old_link: dict[str, str] = {}
    old_title: dict[str, str] = {}
    if _table_exists(con, "entities", "work_link"):
        old_link = {r: str(w) for r, w in con.execute(
            "SELECT raw_performance_id, work_id FROM entities.work_link").fetchall()}
        old_title = {str(w): t for w, t in con.execute(
            "SELECT work_id, canonical_title FROM entities.work").fetchall()}
    used_ids: set[str] = set()
    rows = con.execute("""
        SELECT performance_id, performance_title, genre FROM raw.event_entry_performance
        WHERE performance_title IS NOT NULL AND trim(performance_title) <> ''
    """).fetchall()

    # docs/work_normalization.md / known_issues.md issue #88 & #91: "2-я и
    # 3-я карт. бал." (4 appearances, all Маріинскій, 1895-96) is not a
    # distinct work, and not even a single fixed excerpt-of-one-parent
    # either -- confirmed it's always the 2nd item of a 3-work billing
    # ("[[ballet]], 2nd & 3rd tableaux, [comedy]"), and which ballet it
    # continues genuinely differs per appearance (2 continue "Коппелія",
    # 2 continue "Лебединое озеро") -- so Problem #4's corpus-wide title
    # matching below can never resolve it (there's no title text left to
    # match), and it can't get its own `excerpt_of_work_id` either (that's
    # one FK per work row, not per raw appearance). Pulled out before
    # grouping and resolved separately at the very end, once
    # `title_key_to_work_ids` exists, by looking up whichever performance
    # immediately precedes it in the SAME event and linking straight to
    # that performance's own resolved work -- these 4 raw performance ids
    # never get a work row of their own.
    _BARE_CONTINUATION_TITLE = "2-я и 3-я карт. бал."
    continuation_rows = [r for r in rows if r[1] == _BARE_CONTINUATION_TITLE]
    rows = [r for r in rows if r[1] != _BARE_CONTINUATION_TITLE]

    # Group on title alone first (suffix-stripped, folded) -- genre is
    # decided per-title-group below, not baked into the grouping key from
    # the start, per docs/work_normalization.md Problem #2: a title
    # shouldn't split into "different works" just because genre was
    # blank one printing and filled the next.
    # Step 4 art-form overrides (RG, 2026-10-05): a printed genre that is a
    # confirmed slip for the work's real art form (Коппелія "оп.") is treated as
    # that art form for identity. The printed genre stays verbatim.
    import csv as _csv0
    _ovr_path = Path(__file__).parent / "entity_curation" / "work_artform_overrides.csv"
    artform_override: dict[tuple[str, str | None], str] = {}
    if _ovr_path.exists():
        for r in _csv0.DictReader(open(_ovr_path, encoding="utf-8")):
            artform_override[(_match_key(_title_key(_strip_genre_suffix(r["printed_title"]))),
                              _fold_genre(r["printed_genre"]))] = r["treat_as_art_form"]
    # Curated title aliases (RG, 2026-10-05): a scan-confirmed print typo in a TITLE
    # ("Женихъ, соверш. невѣр. событіе" for Gogol's Женитьба) is matched as the
    # intended title. Matching only: the printed title stays verbatim everywhere.
    # An alias catches every cell printed with that title, in any season: read each one on
    # the scan before adding a row (RG, 2026-10-29; docs/pipeline.md, "Correcting a work").
    _alias_path = Path(__file__).parent / "entity_curation" / "work_title_aliases.csv"
    title_alias: dict[str, str] = {}
    alias_genre: dict[str, str] = {}  # identity genre for a blank printed genre (optional column)
    if _alias_path.exists():
        for r in _csv0.DictReader(open(_alias_path, encoding="utf-8")):
            title_alias[r["printed_title"]] = r["match_as_title"]
            if r.get("as_genre_if_blank"):
                alias_genre[r["printed_title"]] = r["as_genre_if_blank"]
    by_title: dict[str, list[tuple[str, str, str, str | None]]] = defaultdict(list)
    for work_id, title, genre in rows:
        title_key = _title_key(_strip_genre_suffix(title_alias.get(title.strip(), title)))
        raw_fold = _fold_genre(genre) or _fold_genre(alias_genre.get(title.strip()))
        if title_key == _GIMN_TITLE_KEY and raw_fold in _GIMN_CONTAMINATED_GENRE_FOLDS:
            raw_fold = None  # Problem #3: another bill item's title, not a real genre
        ident = _identity_genre(raw_fold)
        ovr = artform_override.get((_match_key(title_key), raw_fold))
        if ovr and ident:
            ident = f"{ovr}|{ident.split('|')[1]}"
        by_title[_match_key(title_key)].append((work_id, title, genre, ident, raw_fold))

    def _dominant_raw_fold(members, canon: str | None) -> str | None:
        # The id uses the most common PRINTED genre fold among members sharing
        # this canonical genre, so a work whose genre spellings don't merge
        # anything keeps the id it had before step 3.
        if canon is None:
            return None
        c = Counter(m[4] for m in members if m[3] == canon)
        return max(c, key=lambda f: (c[f], f == canon)) if c else canon

    def _work_uuid(canonical_title: str, fold: str | None, group_members=None, group_key=None) -> str:
        # Id continuity, the same principle as person ids (entities.person_link):
        # a work inherits the previous run's work_id that most of its raw
        # performances were already linked to, so consolidation never mints a
        # new id for an existing work -- a merged work keeps its largest
        # predecessor's id, and the others go to entities.work_id_crosswalk.
        # Only a work with no linked predecessor (new data, or a first build)
        # gets the computed uuid5 of its dominant printing's title key + genre.
        #
        # An old id goes only to the group that holds MOST of the performances
        # previously linked to it (id_owner, computed below before the loop).
        # Without that, a single retitled line could take a whole work's id --
        # 2026-10-13: «Волшебное зеркало» retitled «1, 3 д. … Волшебное зеркало»
        # became an excerpt group of one, inherited the parent's id, and the
        # parent then fell back to its computed id, the same one: duplicate key.
        if group_members and old_link:
            prev = Counter(old_link[m[0]] for m in group_members if m[0] in old_link)
            for wid, _ in prev.most_common():
                if wid not in used_ids and id_owner.get(wid, (0, group_key))[1] == group_key:
                    used_ids.add(wid)
                    return wid
        base = f"work:{_title_key(_strip_genre_suffix(canonical_title))}|{fold or ''}"
        wid = str(uuid.uuid5(NAMESPACE, base))
        n = 1
        while wid in used_ids:  # never hand out an id twice, whatever the cause
            n += 1
            wid = str(uuid.uuid5(NAMESPACE, f"{base}|{n}"))
        used_ids.add(wid)
        return wid

    def _pick_variant(members: list[tuple[str, str, str, str | None]]) -> tuple[str, str]:
        # Canonical display form = most common verbatim (title, genre) pair
        # actually printed in this group, not a normalized/modernized one.
        counts: dict[tuple[str, str], int] = {}
        for _, title, genre, *_ in members:
            counts[(title, genre)] = counts.get((title, genre), 0) + 1
        (title, genre), _ = max(counts.items(), key=lambda kv: kv[1])
        return title, genre

    work_rows, link_rows, genre_candidate_rows = [], [], []
    title_key_to_work_ids: dict[str, list[str]] = defaultdict(list)
    n_multi_variant = n_genre_merged = 0

    # Which group may inherit each old work id: the one with the most performances
    # previously linked to it (first such group on a tie). Same grouping as the loop below.
    id_owner: dict[str, tuple[int, object]] = {}
    if old_link:
        for title_key, members in by_title.items():
            folds = {m[3] for m in members if m[3]}
            if len(folds) <= 1:
                groups = [((title_key, "__all__"), members)]
            else:
                sub: dict[str | None, list] = defaultdict(list)
                for m in members:
                    sub[m[3]].append(m)
                groups = [((title_key, f), sm) for f, sm in sub.items()]
            for gkey, gm in groups:
                for wid, cnt in Counter(old_link[m[0]] for m in gm if m[0] in old_link).items():
                    if cnt > id_owner.get(wid, (0, None))[0]:
                        id_owner[wid] = (cnt, gkey)

    for title_key, members in by_title.items():
        distinct_folds = {m[3] for m in members if m[3]}  # identity keys: art form + script (step 4)

        if len(distinct_folds) <= 1:
            # Safe: at most one real genre in this title group (rest, if
            # any, just missing) -- merge everything into one work.
            fold = next(iter(distinct_folds), None)
            canonical_title, canonical_genre = _pick_variant(members)
            work_uuid = _work_uuid(canonical_title, _dominant_raw_fold(members, fold), members,
                                   (title_key, "__all__"))
            if len({(t, g) for _, t, g, *_ in members}) > 1:
                n_multi_variant += 1
            if any(m[3] is None for m in members) and fold is not None:
                n_genre_merged += 1
            work_rows.append((work_uuid, canonical_title, canonical_genre, len(members), title_key))
            title_key_to_work_ids[title_key].append(work_uuid)
            for work_id, *_ in members:
                link_rows.append((work_id, work_uuid))
        else:
            # docs/work_normalization.md Open Questions: genuinely
            # different genres under one title are real (Карменъ: оп./
            # бал.), not noise -- never silently merged. Split one work
            # row per distinct genre fold (blank-genre members get their
            # own row too, rather than guessing which real genre they
            # belong to), and record the split for human review.
            sub_groups: dict[str | None, list] = defaultdict(list)
            for m in members:
                sub_groups[m[3]].append(m)
            sub_uuids = {}
            for fold, sub_members in sub_groups.items():
                canonical_title, canonical_genre = _pick_variant(sub_members)
                work_uuid = _work_uuid(canonical_title, _dominant_raw_fold(sub_members, fold), sub_members,
                                       (title_key, fold))
                sub_uuids[fold] = work_uuid
                work_rows.append((work_uuid, canonical_title, canonical_genre, len(sub_members), title_key))
                title_key_to_work_ids[title_key].append(work_uuid)
                for work_id, *_ in sub_members:
                    link_rows.append((work_id, work_uuid))
            genre_candidate_rows.append((title_key, sub_groups, sub_uuids))

    # Problem #4: excerpt/partial-performance titles. Resolved as a second
    # pass over the now-deduplicated work rows, matching the excerpt's
    # extracted base title (folded the same way) against a real work --
    # preferring one whose own genre agrees with the excerpt's genre when
    # the base title is ambiguous (split across >1 work by the step
    # above), never guessing when it isn't resolvable. The excerpt's genre
    # for this comparison is EITHER an inline genre word the regex
    # captured between the act/scene marker and the base title ("1-е д.
    # КОМ. Нахлѣбникъ") OR, when there's no inline word, the excerpt row's
    # own `canonical_genre` field ("3-е д. Аида", genre "оп." on the row
    # itself, nothing inline) -- added 2026-09-25 (issue #87's follow-up)
    # after finding several otherwise-resolvable ambiguous cases (e.g.
    # "3-е д. Аида" against two "Аида" candidates under different genre
    # folds) were left unlinked purely because the only genre signal
    # available was on the row, not inline in the title text.
    excerpt_links: dict[str, tuple[str, str]] = {}  # work_uuid -> (parent_work_id, note)

    def _alias_of(base: str) -> str:
        t = base.strip()
        return title_alias.get(t) or title_alias.get(t.strip(" .,„“«»")) or base
    n_excerpt_matched = n_excerpt_unmatched = 0
    n_excerpt_fallback = 0
    for work_uuid, canonical_title, canonical_genre, _, title_key in work_rows:
        m = _EXCERPT_PREFIX_RE.match(canonical_title) or _EXCERPT_SUFFIX_RE.match(canonical_title)
        fb = None
        if m:
            base_text, note_text, genre_word = m.group("base"), m.group("note"), m.group("genre")
            # an excerpt of an aliased title belongs to the alias's work
            # ("1-е д. Донъ-Кихотъ Ламанчскій" -> Донъ-Кихотъ, RG 2026-10-23)
            base_key = _match_key(_title_key(_alias_of(base_text)))
            if not title_key_to_work_ids.get(base_key):
                fb = _excerpt_fallback(canonical_title)  # main regex split the title in the wrong place
        else:
            fb = _excerpt_fallback(canonical_title)
            if not fb:
                continue
        if fb:
            fb_key = _match_key(_title_key(_alias_of(fb[0])))
            if title_key_to_work_ids.get(fb_key):
                base_text, note_text, genre_word = fb
                base_key = fb_key
            elif not m:
                n_excerpt_unmatched += 1
                continue
        if base_key == title_key or not base_key:
            continue  # guards against a degenerate/self match
        candidates = title_key_to_work_ids.get(base_key, [])
        parent = None
        if len(candidates) == 1:
            parent = candidates[0]
            if fb and base_key == _match_key(_title_key(fb[0])) and genre_word:
                parent_genre = next(g for u, _, g, _, _ in work_rows if u == parent)
                a, b = _art_form(genre_word), _art_form(parent_genre)
                if a and b and a != b:
                    parent = None  # e.g. "Прологъ драмы Псковитянка" vs the opera: a different work
        elif len(candidates) > 1:
            excerpt_genre_raw = genre_word or canonical_genre
            excerpt_genre_raw = _GENITIVE_GENRE_TO_ABBREV.get(excerpt_genre_raw, excerpt_genre_raw)
            excerpt_genre_fold = _identity_genre(_fold_genre(excerpt_genre_raw))
            if excerpt_genre_fold:
                same_genre = [c for c in candidates
                              if _identity_genre(_fold_genre(next(g for u, _, g, _, _ in work_rows if u == c))) == excerpt_genre_fold]
                if len(same_genre) == 1:
                    parent = same_genre[0]
        if parent:
            excerpt_links[work_uuid] = (parent, note_text.strip())
            n_excerpt_matched += 1
            if fb and base_key == _match_key(_title_key(fb[0])) and not (m and _match_key(_title_key(m.group("base"))) == base_key):
                n_excerpt_fallback += 1
        else:
            n_excerpt_unmatched += 1

    # Curated excerpt links (step 2, RG 2026-10-05): excerpts the matchers can't
    # resolve (a genitive base title, an art form the context settles), each with
    # its exact parent work and the basis. A row whose excerpt or parent doesn't
    # match exactly one work is an error, never skipped.
    import csv as _csv
    # Curated parent works (step 2, RG 2026-10-05): a work attested in this corpus
    # ONLY through excerpts, e.g. Pushkin's plays Борисъ Годуновъ / Каменный гость /
    # Русалка, kept apart from the operas of the same name (RG's art-form rule).
    # They have no performances of their own (appearance_count 0) and are NOT
    # registered for automatic excerpt matching, so they can only be reached through
    # work_excerpt_links.csv and can never capture an opera excerpt.
    parents_path = Path(__file__).parent / "entity_curation" / "curated_parent_works.csv"
    if parents_path.exists():
        for row in _csv.DictReader(open(parents_path, encoding="utf-8")):
            uid = str(uuid.uuid5(NAMESPACE, f"curated_work:{row['title']}|{row['genre']}"))
            if uid not in used_ids:
                work_rows.append((uid, row["title"], row["genre"] or None, 0, "curated:" + row["title"]))
                used_ids.add(uid)
    curated_path = Path(__file__).parent / "entity_curation" / "work_excerpt_links.csv"
    if curated_path.exists():
        by_title_genre: dict[tuple[str, str | None], list[str]] = defaultdict(list)
        by_title_only: dict[str, list[str]] = defaultdict(list)
        # Excerpt titles are matched with any final period dropped: a work's display
        # title is its most frequent printing, so a new season printing the same
        # excerpt with a period (1911-12, «1-е д. ком. Нахлѣбникъ.» x8) must not
        # silently orphan the curated row. Two works differing only by that period
        # would give len(ex) == 2 and stop the build below, so nothing is guessed.
        for uid, t_, g_, _, key_ in work_rows:
            by_title_genre[(t_, g_)].append(uid)
            if not str(key_).startswith("curated:"):
                by_title_only[t_.rstrip(".")].append(uid)  # a curated parent is never an excerpt
        for row in _csv.DictReader(open(curated_path, encoding="utf-8")):
            if row.get("excerpt_genre"):
                # matched on title + identity key (art form + script), not the exact
                # printed genre, so a row survives consolidation of genre variants
                key = _identity_genre(_fold_genre(row["excerpt_genre"]))
                ex = [u for u in by_title_only.get(row["excerpt_title"].rstrip("."), [])
                      if _identity_genre(_fold_genre(next(g for w, _, g, _, _ in work_rows if w == u))) == key]
            else:
                ex = by_title_only.get(row["excerpt_title"].rstrip("."), [])
            if not row["parent_title"]:
                # blank parent = RG ruled this excerpt stays UNLINKED; overrides the
                # automatic matcher (2026-11-03: the 1891/1893 Михайловскій «драмы
                # Русалка» acts had been re-linked against her 2026-09-26 ruling)
                if len(ex) != 1:
                    raise SystemExit(f"work_excerpt_links.csv: unlink row {row['excerpt_title']!r} "
                                     f"matches {len(ex)} excerpt works")
                if excerpt_links.pop(ex[0], None):
                    n_excerpt_matched -= 1
                continue
            par = by_title_genre.get((row["parent_title"], row["parent_genre"] or None), [])
            if len(ex) != 1 or len(par) != 1:
                raise SystemExit(f"work_excerpt_links.csv: {row['excerpt_title']!r} -> {row['parent_title']!r} "
                                 f"[{row['parent_genre']}] matches {len(ex)} excerpt / {len(par)} parent works")
            if ex[0] not in excerpt_links:
                n_excerpt_matched += 1
            excerpt_links[ex[0]] = (par[0], row["note"])

    # Resolve the bare-continuation rows pulled out above: each links
    # straight to whichever performance immediately precedes it in the
    # SAME event, never guessed -- if there's no preceding performance,
    # or its own title doesn't resolve to exactly one work, it's left
    # out of entities.work_link entirely rather than forced.
    n_continuation_linked = 0
    for performance_id, _, _ in continuation_rows:
        event_id, _, order_str = performance_id.rpartition("__w")
        order = int(order_str)
        if order <= 1:
            continue
        prev = con.execute(
            "SELECT performance_title, genre FROM raw.event_entry_performance "
            "WHERE event_id = ? AND performance_order = ?",
            [event_id, str(order - 1)],
        ).fetchone()
        if not prev or not prev[0]:
            continue
        prev_title, prev_genre = prev
        prev_title_key = _match_key(_title_key(_strip_genre_suffix(prev_title)))
        candidates = title_key_to_work_ids.get(prev_title_key, [])
        target = None
        if len(candidates) == 1:
            target = candidates[0]
        elif len(candidates) > 1:
            # Same genre-fold tiebreak as the excerpt-linking pass above --
            # "Коппелія"/"Лебединое озеро" both split into >1 real genre
            # (Problem #3), so the preceding performance's own printed
            # genre ("бал.") is what actually picks out the right one.
            prev_genre_fold = _identity_genre(_fold_genre(prev_genre)) if prev_genre else None
            if prev_genre_fold:
                same_genre = [c for c in candidates
                              if _identity_genre(_fold_genre(next(g for u, _, g, _, _ in work_rows if u == c))) == prev_genre_fold]
                if len(same_genre) == 1:
                    target = same_genre[0]
        if target:
            link_rows.append((performance_id, target))
            n_continuation_linked += 1

    # Drop the dependent table first -- entities.work_link's FK reference
    # blocks CREATE OR REPLACE on entities.work otherwise, which would
    # silently break re-running this script a second time.
    con.execute("DROP TABLE IF EXISTS entities.work_link")
    con.execute("DROP TABLE IF EXISTS entities.work_genre_candidate")
    con.execute("""
        CREATE OR REPLACE TABLE entities.work (
            work_id UUID PRIMARY KEY,
            canonical_title VARCHAR,
            canonical_genre VARCHAR,
            appearance_count INTEGER,
            excerpt_of_work_id UUID,
            excerpt_note VARCHAR
        )
    """)
    # excerpt_of_work_id deliberately has no REFERENCES constraint -- it's
    # self-referential (an excerpt's parent is itself another work row),
    # and DuckDB's FK enforcement rejects a later UPDATE on a table whose
    # own primary key has *any* incoming FK, self-referential or not (same
    # reason entities.person_merge_log's docstring gives for skipping a
    # real FK into entities.person). Python already guarantees every
    # excerpt_links value is a work_id that exists in work_rows.
    con.executemany(
        "INSERT INTO entities.work VALUES (?, ?, ?, ?, NULL, NULL)",
        [(uid, t, g, n) for uid, t, g, n, _ in work_rows],
    )
    con.executemany(
        "UPDATE entities.work SET excerpt_of_work_id = ?, excerpt_note = ? WHERE work_id = ?",
        [(parent, note, uid) for uid, (parent, note) in excerpt_links.items()],
    )

    con.execute("""
        CREATE TABLE entities.work_link (
            raw_performance_id VARCHAR PRIMARY KEY,
            work_id UUID REFERENCES entities.work(work_id)
        )
    """)
    con.executemany("INSERT INTO entities.work_link VALUES (?, ?)", link_rows)

    # entities.work_id_crosswalk (append-only): every work_id that stopped
    # existing because its printings were consolidated into another work,
    # derived exactly from the raw performances that moved, so anyone holding
    # an old id (e.g. from a published research_dataset) can follow it.
    con.execute("""
        CREATE TABLE IF NOT EXISTS entities.work_id_crosswalk (
            old_work_id UUID, new_work_id UUID, old_canonical_title VARCHAR,
            n_performances INTEGER, recorded_on DATE,
            PRIMARY KEY (old_work_id, new_work_id))""")
    new_ids = {uid for uid, *_ in work_rows}
    moved: dict[tuple[str, str], int] = defaultdict(int)
    for rid, new_w in link_rows:
        old_w = old_link.get(rid)
        if old_w and old_w != new_w and old_w not in new_ids:
            moved[(old_w, new_w)] += 1
    already = {(str(a), str(b)) for a, b in con.execute(
        "SELECT old_work_id, new_work_id FROM entities.work_id_crosswalk").fetchall()}
    xw = [(o, n, old_title.get(o), k) for (o, n), k in moved.items() if (o, n) not in already]
    if xw:
        con.executemany("INSERT INTO entities.work_id_crosswalk VALUES (?, ?, ?, ?, current_date)", xw)
        print(f"  {len(xw)} retired work_id(s) recorded in entities.work_id_crosswalk")

    # entities.work_genre_candidate: every title split across >1 real
    # genre, for human review (docs/work_normalization.md's Open
    # Questions -- some splits are genuine adaptations, e.g. Карменъ
    # оп./бал., others are OCR noise on one genre word, e.g. Фаустъ's
    # "драм. поэма" variants -- never auto-decided here).
    #
    # likely_cross_language flags the subset that needs NO review at all:
    # checked whether genre-abbreviation edit distance could safely
    # auto-resolve any of this (mirroring Person's tenure/Wikidata
    # corroboration) and confirmed it can't -- "оп." vs "бал." (a real
    # Карменъ-style distinct adaptation) sits at the same small edit
    # distance as genuine OCR noise, because genre abbreviations are too
    # short for distance to distinguish "typo" from "different word".
    # Script IS a safe, deterministic signal though: Cyrillic vs Latin
    # genre abbreviations are always genuinely different languages
    # (never folded, by design -- see _fold_genre), so a title whose
    # variants span more than one script is already correctly resolved,
    # not actually ambiguous. Confirmed against the real data: 49 of 355
    # titles (14%) are cross-language and need no action. (An earlier
    # throwaway analysis script put this at 98 by miscounting a blank/
    # missing genre as its own "script" -- this in-pipeline version
    # excludes blanks and is the correct number.)
    con.execute("""
        CREATE TABLE entities.work_genre_candidate (
            candidate_id UUID PRIMARY KEY,
            title_key VARCHAR,
            work_id UUID REFERENCES entities.work(work_id),
            canonical_title VARCHAR,
            canonical_genre VARCHAR,
            appearance_count INTEGER,
            likely_cross_language BOOLEAN
        )
    """)
    genre_candidate_insert_rows = []
    work_lookup = {uid: (t, g, n) for uid, t, g, n, _ in work_rows}
    n_cross_language = 0
    for title_key, sub_groups, sub_uuids in genre_candidate_rows:
        scripts = {fold.split("|")[1] for fold in sub_groups if fold}
        cross_lang = len(scripts) > 1
        if cross_lang:
            n_cross_language += 1
        for fold, sub_members in sub_groups.items():
            work_uuid = sub_uuids[fold]
            t, g, n = work_lookup[work_uuid]
            candidate_id = str(uuid.uuid5(NAMESPACE, f"work_genre_candidate:{work_uuid}"))
            genre_candidate_insert_rows.append((candidate_id, title_key, work_uuid, t, g, n, cross_lang))
    con.executemany(
        "INSERT INTO entities.work_genre_candidate VALUES (?, ?, ?, ?, ?, ?, ?)",
        genre_candidate_insert_rows,
    )

    n_excluded = con.execute(
        "SELECT count(*) FROM raw.event_entry_performance WHERE performance_title IS NULL OR trim(performance_title) = ''"
    ).fetchone()[0]
    print(f"entities.work: {len(work_rows)} resolved works from {len(rows)} raw appearances "
          f"({n_excluded} excluded: blank performance_title, see known_issues.md)")
    print(f"  {n_multi_variant} works were printed under more than one raw spelling variant "
          f"and collapsed into one entity by canonicalization")
    print(f"  {n_genre_merged} title groups merged a blank-genre printing into an existing "
          f"non-blank-genre work (Problem #2)")
    print(f"  {len(genre_candidate_rows)} title(s) split across >1 real genre, flagged in "
          f"entities.work_genre_candidate ({len(genre_candidate_insert_rows)} rows) -- "
          f"{n_cross_language} are cross-language (already correctly resolved, no action needed), "
          f"{len(genre_candidate_rows) - n_cross_language} genuinely need a human review decision")
    print(f"  ({n_excerpt_fallback} of the excerpt links below came from the step-2 fallback matcher)")
    print(f"  {n_excerpt_matched} excerpt/partial-performance titles linked to a parent work "
          f"({n_excerpt_unmatched} excerpt-shaped titles left unlinked -- ambiguous or garbled, "
          f"see docs/work_normalization.md)")
    print(f"  {n_continuation_linked}/{len(continuation_rows)} bare same-billing-continuation "
          f"performances (\"{_BARE_CONTINUATION_TITLE}\") linked directly to their preceding "
          f"performance's work, no separate work row created")


def export_work_genre_review_queue(con: duckdb.DuckDBPyConnection, out_path: Path) -> None:
    """Every title split across >1 real genre that ISN'T already resolved
    by the cross-language check (entities.work_genre_candidate.
    likely_cross_language), grouped so a reviewer sees all the competing
    genre variants for one title together -- not a Yes/No queue like
    Person's, since there's no single pairwise decision: for each title,
    the researcher decides which (if any) of the listed work_ids are
    actually the same work and should be merged by hand, versus genuinely
    distinct adaptations to leave alone (docs/work_normalization.md's
    Карменъ оп./бал. example). Cross-language titles are deliberately
    excluded -- they're already correctly separate (different genre
    language = different genre, by design), not an open question."""
    import csv as csv_module

    rows = con.execute("""
        SELECT title_key, work_id, canonical_title, canonical_genre, appearance_count
        FROM entities.work_genre_candidate
        WHERE NOT likely_cross_language
        ORDER BY appearance_count DESC, title_key
    """).fetchall()

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv_module.writer(f)
        w.writerow(["title_key", "work_id", "canonical_title", "canonical_genre",
                    "appearance_count", "same_work_as (list work_ids to merge, or leave blank)"])
        for title_key, work_id, title, genre, n in rows:
            w.writerow([title_key, work_id, title, genre, n, ""])
    n_titles = len({r[0] for r in rows})
    print(f"{n_titles} titles ({len(rows)} work rows) needing genre review -> {out_path} "
          f"(utf-8-sig, ready for Sheets/Excel import; sorted by appearance_count so the "
          f"highest-impact titles come first)")


# Matches the printed homonym-disambiguating suffix ("Петровъ 2-й",
# "Алексѣева 1-я") -- confirmed against the real data (336/2,569 distinct
# family_name values match this exact shape: a space, digit(s), hyphen,
# "й" or "я"). Kept as its own field rather than folded into the name key,
# specifically so two different real people sharing a surname are never
# merged just because one appearance happened to drop the suffix.
#
# Character class matches build_duckdb.py's analysis-layer ordinal regex
# exactly ([0-9IVXІ]+-(?:й|я|е)) -- this one used to be digit-only
# (\d+-(?:й|я)), which silently missed every Roman/Cyrillic-numeral ordinal
# ("І-я") and every "е" suffix ("1-е"). Because entities.person's canonical
# fields were computed from THIS regex against raw (uncleaned) text rather
# than analysis.person_entry_clean, every row the narrower regex missed fell
# through to canonical fields visibly out of sync with the pipeline's own
# corrected data -- confirmed as a real, published-data bug affecting 253
# records across all 6 entity types (docs/eval/known_issues.md #41), not a
# theoretical one.
_ORDINAL_RE = re.compile(r"^(.*?)\s+([0-9IVXІ]+-(?:й|я|е))\.?\s*$")


def _split_ordinal(family_name: str) -> tuple[str, str | None]:
    m = _ORDINAL_RE.match(family_name.strip())
    if m:
        return m.group(1).strip(), m.group(2)
    return family_name.strip(), None


# The ordinal-in-first_name / concatenated-first+patronymic shapes this
# function used to recover here directly from raw text (101/20,528 rows,
# plus several more shapes found later) are now resolved upstream by
# analysis.person_entry_clean before build_person_tier1 ever sees the row
# (docs/eval/known_issues.md #35-#37) -- no separate recovery step is needed
# here any more; _split_ordinal below is the only piece of that logic this
# module still needs, applied to family_name_clean (which analysis already
# appends the ordinal onto, e.g. "Иванова 4-я").


def _name_key(text: str | None) -> str:
    # Blank/missing is its own equivalence class, not a wildcard -- a row
    # missing a patronymic only matches another row ALSO missing one,
    # never one that has it filled in. Conservative on purpose: this is
    # the auto-accept tier, a missed merge is far cheaper than a wrong one.
    if not text:
        return ""
    t = text.strip().lower()
    for old, new in _VOWEL_FOLD.items():
        t = t.replace(old, new)
    return re.sub(r"\s+", " ", t)


def _table_exists(con: duckdb.DuckDBPyConnection, schema: str, table: str) -> bool:
    return bool(con.execute(
        "SELECT 1 FROM information_schema.tables WHERE table_schema = ? AND table_name = ?",
        [schema, table],
    ).fetchone())


def _snapshot_person_candidate_status(con: duckdb.DuckDBPyConnection) -> dict[tuple[str, str], str]:
    """Must be called before build_person_tier1 runs -- Tier 1 drops
    entities.person_candidate (its FK into entities.person would otherwise
    block CREATE OR REPLACE TABLE person on a second run), which would
    silently discard every human review decision on each re-run if they
    weren't captured first."""
    if not _table_exists(con, "entities", "person_candidate"):
        return {}
    # Cast to str explicitly -- DuckDB returns UUID columns as uuid.UUID
    # objects, but build_person_tier2_candidates keys its lookup on the str()
    # forms already used everywhere else in this module. A type mismatch
    # here would make every lookup silently miss and fall back to
    # "pending", discarding every human review decision on each re-run.
    return {
        (str(a), str(b)): status for a, b, status in
        con.execute("SELECT person_id_1, person_id_2, status FROM entities.person_candidate").fetchall()
    }


def _canonicalize_person(person_id: str, members: list[tuple]) -> tuple:
    """Computes a person's canonical display fields from a list of
    (entry_id, base_family, ordinal, first, patronymic, season) member
    tuples.

    Votes (base, ordinal) and (first, patronymic) as two INDEPENDENT pairs,
    not one fully joint 4-way tuple. That distinction matters and was
    confirmed both ways against real data this session: independent
    per-FIELD votes can Frankenstein a first_name from one variant with a
    patronymic fragment from another that never co-occurred on any single
    printed entry (the Пуни case -- "Леонтина-Констанція" paired with a
    stray leftover "-Констанція"). But a single fully joint 4-way vote is
    too strict whenever family-name noise and patronymic noise vary for
    UNRELATED reasons on different entries (the Ѳедорова/Екатерина case --
    3 of 4 entries agree on the family spelling, 2 of 4 agree on the
    patronymic spelling, but because the noisy entries aren't the same
    ones, all 4 full tuples end up distinct and a real majority on each
    half individually gets discarded in favor of an arbitrary tie-break).
    Two independent pair-votes is the version actually validated by hand
    against the real data before being folded into this function.

    Shared by build_person_tier1 (a person's first canonicalization, from
    whatever entries it starts with) and _refresh_canonical_fields (every
    later re-canonicalization, from whatever entries it ends with after
    Tier 2/tenure/Wikidata merging changes membership) -- deliberately the
    SAME function, so a survivor's display fields can never again go stale
    relative to its actual current entry set the way #41 found them to
    (both the original raw-vs-clean-input bug, and the narrower but
    structurally identical gap this same fix uncovered: a Tier-2 merge
    absorbing entries into a survivor never recomputed anything from them,
    so the survivor kept whatever fields its own original, sometimes much
    smaller, pre-merge cluster happened to produce)."""
    (base, ordinal), _ = Counter((m[1], m[2]) for m in members).most_common(1)[0]
    (first_name, patronymic), _ = Counter((m[3], m[4]) for m in members).most_common(1)[0]
    seasons = sorted({m[5] for m in members if m[5]})
    tier1_key = "|".join(
        [_name_key(base), ordinal or "", _name_key(first_name), _name_key(patronymic)]
    )
    display_name = base + (f" {ordinal}" if ordinal else "")
    name_parts = [p for p in (first_name, patronymic) if p]
    if name_parts:
        display_name += ", " + " ".join(name_parts)
    return (
        person_id, display_name, base, first_name, patronymic, ordinal,
        seasons[0] if seasons else None, seasons[-1] if seasons else None,
        tier1_key, None,
    )


def build_person_tier1(con: duckdb.DuckDBPyConnection) -> None:
    # Source from analysis.person_entry's already-cleaned columns, not raw
    # text -- raw still carries every ordinal-misplacement/homoglyph/
    # concatenation shape the analysis layer exists specifically to resolve
    # (docs/eval/known_issues.md #35-#37), and re-deriving a second, weaker
    # version of that same cleanup here (the old behavior) is exactly what
    # let entities.person's canonical fields drift out of sync with it (#41).
    rows = con.execute("""
        SELECT r.entry_id, ae.family_name_clean, ae.first_name_clean, ae.patronymic_clean, p.season
        FROM raw.person_entry r
        JOIN analysis.person_entry ae ON ae.entry_id = r.entry_id
        JOIN raw.source_pages p ON p.page_id = r.page_id
        WHERE ae.family_name_clean IS NOT NULL AND trim(ae.family_name_clean) <> ''
    """).fetchall()

    # Person UUIDs must survive across re-runs (docs/research_dataset.md's
    # "person can't be uuid5'd from name text" rationale) -- but reuse is now
    # keyed on ENTRY MEMBERSHIP via entities.person_link, not on a recomputed
    # tier1_key string happening to match its old value. This is the fix for
    # #41's root cause: the previous string-keyed reuse meant any future
    # improvement to the name-cleaning logic below (exactly what this same
    # commit just made) would silently change affected rows' tier1_key,
    # miss the old string in `existing`, mint a brand-new UUID, and orphan
    # every merge decision ever made against the old one -- both this
    # pipeline's own Tier 2 AND the 287+ merges applied directly against
    # entities.person this session (#38, #40) that never went through Tier 2
    # at all. entities.person_link is always fully resolved to each entry's
    # current living survivor as of the end of the previous run
    # (_repoint_all_superseded's guarantee), so "what person_id is this exact
    # entry_id linked to right now" is ground truth that no amount of
    # improving the matching logic can ever invalidate.
    entry_to_current_person: dict[str, str] = {}
    if _table_exists(con, "entities", "person_link"):
        entry_to_current_person = {
            entry_id: str(person_id) for entry_id, person_id in con.execute(
                "SELECT entry_id, person_id FROM entities.person_link"
            ).fetchall()
        }

    # Tombstoned rows are carried forward completely unchanged -- CLAUDE.md's
    # explicit "repoint person_link to the survivor, tombstone the loser,
    # never delete" convention. A superseded person_id has, by definition, no
    # entries in person_link any more (they were all repointed to the
    # survivor), so it would never appear in entry_to_current_person and
    # would simply vanish from entities.person on a CREATE OR REPLACE if not
    # explicitly preserved here.
    tombstone_rows: list[tuple] = []
    if _table_exists(con, "entities", "person"):
        tombstone_rows = con.execute("""
            SELECT person_id, display_name, canonical_family_name, canonical_first_name,
                   canonical_patronymic, ordinal_suffix, first_attested_season,
                   last_attested_season, tier1_key, superseded_by_person_id
            FROM entities.person WHERE superseded_by_person_id IS NOT NULL
        """).fetchall()

    # Split into entries that already have a resolved identity (reuse it
    # unconditionally -- this is what makes continuity airtight) and entries
    # never linked before (genuinely new raw data), which still need fresh
    # tier1-key clustering among themselves the same way this function
    # always worked.
    existing_members: dict[str, list[tuple]] = defaultdict(list)
    new_clusters: dict[str, list[tuple]] = defaultdict(list)
    for entry_id, family_clean, first_clean, patronymic_clean, season in rows:
        base, ordinal = _split_ordinal(family_clean)
        member = (entry_id, base, ordinal, first_clean, patronymic_clean, season)
        current_pid = entry_to_current_person.get(entry_id)
        if current_pid:
            existing_members[current_pid].append(member)
        else:
            tier1_key = "|".join(
                [_name_key(base), ordinal or "", _name_key(first_clean), _name_key(patronymic_clean)]
            )
            new_clusters[tier1_key].append(member)

    person_rows, link_rows = list(tombstone_rows), []
    n_multi = 0
    for person_id, members in existing_members.items():
        if len(members) > 1:
            n_multi += 1
        person_rows.append(_canonicalize_person(person_id, members))
        for entry_id, *_ in members:
            link_rows.append((entry_id, person_id, "exact_normalized", 1.0))
    for tier1_key, members in new_clusters.items():
        person_id = str(uuid.uuid4())
        if len(members) > 1:
            n_multi += 1
        person_rows.append(_canonicalize_person(person_id, members))
        for entry_id, *_ in members:
            link_rows.append((entry_id, person_id, "exact_normalized", 1.0))

    if new_clusters:
        print(f"  {sum(len(m) for m in new_clusters.values())} entry(s) never seen before "
              f"in {len(new_clusters)} freshly-clustered person(s)")
    if tombstone_rows:
        print(f"  {len(tombstone_rows)} previously-tombstoned person(s) carried forward unchanged")

    # Same drop-dependent-first fix as build_work -- any table with an FK
    # into person (person_link, and person_candidate once Tier 2 has run)
    # would otherwise block CREATE OR REPLACE on person on a second run.
    con.execute("DROP TABLE IF EXISTS entities.person_link")
    con.execute("DROP TABLE IF EXISTS entities.person_candidate")
    con.execute("""
        CREATE OR REPLACE TABLE entities.person (
            person_id UUID PRIMARY KEY,
            display_name VARCHAR,
            canonical_family_name VARCHAR,
            canonical_first_name VARCHAR,
            canonical_patronymic VARCHAR,
            ordinal_suffix VARCHAR,
            first_attested_season VARCHAR,
            last_attested_season VARCHAR,
            tier1_key VARCHAR,
            superseded_by_person_id UUID
        )
    """)
    con.executemany("INSERT INTO entities.person VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", person_rows)

    con.execute("""
        CREATE TABLE entities.person_link (
            entry_id VARCHAR PRIMARY KEY,
            person_id UUID REFERENCES entities.person(person_id),
            match_method VARCHAR,
            match_confidence DOUBLE
        )
    """)
    con.executemany("INSERT INTO entities.person_link VALUES (?, ?, ?, ?)", link_rows)

    n_excluded = con.execute(
        "SELECT count(*) FROM raw.person_entry WHERE family_name IS NULL OR trim(family_name) = ''"
    ).fetchone()[0]
    n_live = len(existing_members) + len(new_clusters)
    print(f"entities.person (Tier 1): {n_live} live people ({len(tombstone_rows)} tombstoned, carried "
          f"forward unchanged) from {len(rows)} roster appearances ({n_excluded} excluded: blank family_name)")
    print(f"  {n_multi} people matched by exact normalized name across more than one appearance")


def _levenshtein(a: str, b: str) -> int:
    if a == b:
        return 0
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        cur = [i] + [0] * len(b)
        for j, cb in enumerate(b, start=1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb))
        prev = cur
    return prev[-1]


# Small typo-scale edits only (1-2 characters) -- this is meant to catch
# spelling slips like Григорьевичъ/Тригорьевичъ, not surface loosely
# similar-but-different names. Every candidate here still requires the
# OTHER two of the three name components (see the two blocking strategies
# below) to match exactly first, so this threshold only has to discriminate
# within an already narrow, plausible set -- it doesn't have to do the
# whole job alone.
MAX_EDIT_DISTANCE = 2


def build_person_tier2_candidates(
    con: duckdb.DuckDBPyConnection, existing_status: dict[tuple[str, str], str]
) -> None:
    persons = con.execute("""
        SELECT person_id, display_name, tier1_key FROM entities.person
        WHERE superseded_by_person_id IS NULL AND tier1_key IS NOT NULL
    """).fetchall()

    parsed = []
    for person_id, display_name, tier1_key in persons:
        fam, ordinal, first, pat = tier1_key.split("|")
        parsed.append((str(person_id), display_name, fam, ordinal, first, pat))

    # Two targeted blocking strategies, not one loose fuzzy pass over all
    # ~3,900 people (a full O(n^2) compare would surface far too much noise
    # for a human reviewer to work through). Each blocks on 2 of the 3 name
    # components matching EXACTLY, and only fuzzy-compares the third --
    # narrows candidates to pairs already plausible on 2/3 of the name,
    # same discipline as requiring ordinal_suffix to match exactly in Tier 1.
    by_fam_first_ord: dict[tuple, list] = defaultdict(list)   # -> compare patronymic
    by_first_pat_ord: dict[tuple, list] = defaultdict(list)   # -> compare family name
    for p in parsed:
        _, _, fam, ordinal, first, pat = p
        by_fam_first_ord[(fam, first, ordinal)].append(p)
        by_first_pat_ord[(first, pat, ordinal)].append(p)

    candidates: dict[tuple[str, str], tuple[float, str]] = {}

    def consider(p1, p2, field_idx: int, reason: str) -> None:
        id1, id2 = p1[0], p2[0]
        if id1 == id2:
            return
        dist = _levenshtein(p1[field_idx], p2[field_idx])
        if 0 < dist <= MAX_EDIT_DISTANCE:
            key = (id1, id2) if id1 < id2 else (id2, id1)
            score = 1 - dist / max(len(p1[field_idx]), len(p2[field_idx]), 1)
            if key not in candidates or score > candidates[key][0]:
                candidates[key] = (score, reason)

    for group in by_fam_first_ord.values():
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                consider(group[i], group[j], 5, "patronymic_variant")  # index 5 = pat
    for group in by_first_pat_ord.values():
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                consider(group[i], group[j], 2, "family_name_variant")  # index 2 = fam

    display = {p[0]: p[1] for p in parsed}

    # A reviewed decision was keyed by the person ids current when it was made.
    # A later rebuild can merge one side into a NEW survivor id, so look each
    # side up through the supersede chain first -- otherwise the decision
    # silently falls back to "pending" (2026-10-06: 5 rejected pairs lost this
    # way, e.g. Гренбергъ Софья Павловна / Карловна).
    sup = {str(a): (str(b) if b is not None else None) for a, b in con.execute(
        "SELECT person_id, superseded_by_person_id FROM entities.person").fetchall()}

    def _live(pid: str) -> str:
        seen = set()
        while sup.get(pid) and pid not in seen:
            seen.add(pid)
            pid = sup[pid]
        return pid

    resolved_status: dict[tuple[str, str], str] = {}
    for (a, b), st in existing_status.items():
        la, lb = _live(a), _live(b)
        if la != lb:
            k = (la, lb) if la < lb else (lb, la)
            if st != "pending" or k not in resolved_status:
                resolved_status[k] = st
    # A reviewed decision beats "pending": a stale reviewed row (keyed by an id
    # that has since been merged) and a fresh pending row for the same live pair
    # can both be in the snapshot.
    for k, st in existing_status.items():
        if st != "pending" or k not in resolved_status:
            resolved_status.setdefault(k, st) if st == "pending" else resolved_status.__setitem__(k, st)
    existing_status = resolved_status

    rows = []
    for (id1, id2), (score, reason) in candidates.items():
        candidate_id = str(uuid.uuid5(NAMESPACE, f"person_candidate:{id1}|{id2}"))
        status = existing_status.get((id1, id2), "pending")
        rows.append((candidate_id, id1, id2, display[id1], display[id2], score, reason, status))

    con.execute("DROP TABLE IF EXISTS entities.person_candidate")
    con.execute("""
        CREATE TABLE entities.person_candidate (
            candidate_id UUID PRIMARY KEY,
            person_id_1 UUID REFERENCES entities.person(person_id),
            person_id_2 UUID REFERENCES entities.person(person_id),
            display_1 VARCHAR,
            display_2 VARCHAR,
            similarity_score DOUBLE,
            match_reason VARCHAR,
            status VARCHAR,
            tenure_signal VARCHAR,
            tenure_evidence VARCHAR
        )
    """)
    con.executemany(
        "INSERT INTO entities.person_candidate VALUES (?, ?, ?, ?, ?, ?, ?, ?, NULL, NULL)", rows
    )

    n_preserved = sum(1 for r in rows if r[7] != "pending")
    print(f"entities.person_candidate: {len(rows)} candidate pairs "
          f"({sum(1 for r in rows if r[6] == 'patronymic_variant')} patronymic variants, "
          f"{sum(1 for r in rows if r[6] == 'family_name_variant')} family-name variants)")
    if n_preserved:
        print(f"  {n_preserved} already-reviewed decisions preserved from a previous run")


def _annotate_tenure_signal(con: duckdb.DuckDBPyConnection) -> None:
    """Attaches an independent corroborating/contradicting signal to every
    Tier 2 candidate pair, run every time (not just for pending pairs) so
    the evidence behind a decision -- auto or human -- stays visible in the
    exported data: raw.person_entry_service.start_date_undate is a real
    historical fact ("in service since 3 September 1881") that gets reprinted
    identically in every later yearbook the same person appears in, so two
    near-identical names that also share an exact start date is much
    stronger evidence than name similarity alone -- confirmed against the
    real data: 800/851 pending Tier 2 pairs (94%) shared at least one exact
    start date. tenure_signal is one of:
      - 'shared_start_date'  -- at least one exact match, strong corroboration
      - 'conflicting_dates'  -- both sides have dates, none match
      - 'no_date_data'       -- one or both sides have no person_entry_service row
    """
    con.execute("""
        CREATE OR REPLACE TEMP TABLE _pc_dates AS
        WITH person_dates AS (
            SELECT pl.person_id, sp.start_date_undate
            FROM entities.person_link pl
            JOIN raw.person_entry_service sp ON sp.entry_id = pl.entry_id
            WHERE sp.start_date_undate IS NOT NULL
        ),
        d1 AS (
            SELECT pc.candidate_id, list(DISTINCT pd.start_date_undate) AS dates_1
            FROM entities.person_candidate pc
            JOIN person_dates pd ON pd.person_id = pc.person_id_1
            GROUP BY 1
        ),
        d2 AS (
            SELECT pc.candidate_id, list(DISTINCT pd.start_date_undate) AS dates_2
            FROM entities.person_candidate pc
            JOIN person_dates pd ON pd.person_id = pc.person_id_2
            GROUP BY 1
        )
        SELECT pc.candidate_id,
               coalesce(len(d1.dates_1), 0) AS n1,
               coalesce(len(d2.dates_2), 0) AS n2,
               list_intersect(d1.dates_1, d2.dates_2) AS shared_dates
        FROM entities.person_candidate pc
        LEFT JOIN d1 ON d1.candidate_id = pc.candidate_id
        LEFT JOIN d2 ON d2.candidate_id = pc.candidate_id
    """)
    con.execute("""
        UPDATE entities.person_candidate pc
        SET tenure_signal = CASE
                WHEN t.n1 = 0 OR t.n2 = 0 THEN 'no_date_data'
                WHEN len(t.shared_dates) > 0 THEN 'shared_start_date'
                ELSE 'conflicting_dates'
            END,
            tenure_evidence = CASE
                WHEN t.shared_dates IS NOT NULL AND len(t.shared_dates) > 0
                    THEN array_to_string(t.shared_dates, ', ')
                ELSE NULL
            END
        FROM _pc_dates t
        WHERE pc.candidate_id = t.candidate_id
    """)
    con.execute("DROP TABLE _pc_dates")


def build_ordinal_shift_candidates(con: duckdb.DuckDBPyConnection,
                                   prior_status: dict | None = None) -> None:
    """Pairs that are one person whose printed ORDINAL changed between years.

    RG, confirmed 2026-10-12: an ordinal is relative to who else is in the
    company that season, never a stable identifier. When a senior
    same-surname colleague leaves, everyone below shifts up -- Сергѣй
    Ивановичъ Пономаревъ is `2-й` while Иванъ Ивановичъ is `1-й`, and
    becomes `1-й` once Иванъ goes. The Graduates lists print no ordinal at
    all, so the same person arrives ordinal-less and acquires one.

    Tier 1 keys identity on the ordinal by design, and BOTH Tier 2 blocking
    keys contain it, so these records are never even compared -- which is
    why `research.person` held NINE Пономаревъ rows for four real men and
    no candidate pair was ever proposed. docs/person_normalization.md
    already describes the phenomenon; its remedy is a shared Wikidata QID,
    which a corps dancer will never have.

    The corpus supplies its own corroborator and this pipeline already
    trusts it: the printed service start date. Every Сергѣй Ивановичъ
    record, ordinal-less and `2-й` and `1-й` alike, prints
    `съ 1 іюня 1901 г.`.

    Emitted as candidates, NOT merges. Only the pairs that also clear a
    second, independent signal get `tenure_signal='shared_start_date'`,
    which is what `apply_tenure_corroboration` auto-confirms (RG: queue
    them, "and only [auto-confirm] if they have corroboration elsewhere").
    The rest carry `shared_start_date_ordinal_only`, which that rule does
    not match, so they wait for a human.
    """
    rows = con.execute("""
        SELECT p.person_id, p.canonical_family_name,
               coalesce(p.canonical_first_name, ''), coalesce(p.canonical_patronymic, ''),
               coalesce(p.ordinal_suffix, ''), p.display_name,
               sp.season, sp.city, sp.entity_type, s.start_date_undate
        FROM entities.person p
        JOIN entities.person_link pl ON pl.person_id = p.person_id
        JOIN raw.person_entry pe ON pe.entry_id = pl.entry_id
        JOIN raw.source_pages sp ON sp.page_id = pe.page_id
        LEFT JOIN raw.person_entry_service s ON s.entry_id = pe.entry_id
        WHERE p.superseded_by_person_id IS NULL
          AND p.canonical_family_name IS NOT NULL
    """).fetchall()
    info: dict = {}
    for pid, fam, first, pat, ordn, disp, season, city, etype, sd in rows:
        e = info.setdefault(str(pid), {
            "fam": fam, "first": first, "pat": pat, "ord": ordn, "disp": disp,
            "seasons": set(), "cities": set(), "sections": set(), "starts": set()})
        e["seasons"].add(season); e["cities"].add(city); e["sections"].add(etype)
        if sd:
            e["starts"].add(sd)

    by_name: dict = defaultdict(list)
    for pid, e in info.items():
        by_name[(e["fam"], e["first"])].append(pid)

    def patronymic_compatible(a: dict, b: dict) -> bool:
        # One side blank is the Graduates case, which prints no patronymic.
        return a["pat"] == b["pat"] or not a["pat"] or not b["pat"]

    raw_pairs = []
    for pids in by_name.values():
        for i in range(len(pids)):
            for j in range(i + 1, len(pids)):
                a, b = info[pids[i]], info[pids[j]]
                if a["ord"] == b["ord"] or not patronymic_compatible(a, b):
                    continue
                shared = a["starts"] & b["starts"]
                if shared:
                    raw_pairs.append((pids[i], pids[j], sorted(shared)[0]))

    # A blank-patronymic record whose partners disagree about the patronymic
    # cannot be auto-confirmed with either: `Иванова 4-я, Надежда` shares a
    # start date with Надежда Михайловна AND Надежда Сергѣевна, two women.
    partner_pats: dict = defaultdict(set)
    for a, b, _ in raw_pairs:
        if info[b]["pat"]:
            partner_pats[a].add(info[b]["pat"])
        if info[a]["pat"]:
            partner_pats[b].add(info[a]["pat"])
    ambiguous = {pid for pid, pats in partner_pats.items() if len(pats) > 1}

    prior_status = prior_status or {}
    # Like the shared-start builder: never re-propose a pair a human split or rejected. (Before 2026-11-02 this builder
    # skipped neither, and looked prior decisions up by candidate_id while the snapshot is keyed by the id pair, so a
    # rejection came back as pending on the next run -- found with the Егорова Марія/Любовь split.)
    decided = {frozenset((str(a), str(b))) for a, b in con.execute(
        "SELECT person_id_1, person_id_2 FROM entities.person_merge_log "
        "WHERE status = 'rejected'").fetchall()} if _table_exists(con, "entities", "person_merge_log") else set()
    apart = _keep_apart_pairs(con)
    out, n_corroborated = [], 0
    for a, b, date in raw_pairs:
        if frozenset((a, b)) in decided or frozenset((a, b)) in apart:
            continue
        ea, eb = info[a], info[b]
        disjoint = not (ea["seasons"] & eb["seasons"])
        pat_agree = bool(ea["pat"] and eb["pat"] and ea["pat"] == eb["pat"])
        same_ctx = bool(ea["sections"] & eb["sections"] and ea["cities"] & eb["cities"])
        corroborated = (disjoint and (pat_agree or same_ctx)
                        and a not in ambiguous and b not in ambiguous)
        n_corroborated += corroborated
        key = (a, b) if a < b else (b, a)
        cid = uuid.uuid5(NAMESPACE, f"ordinal_shift:{key[0]}|{key[1]}")
        status = prior_status.get((key[0], key[1]), prior_status.get(str(cid), "pending"))
        out.append((str(cid), key[0], key[1], info[key[0]]["disp"], info[key[1]]["disp"],
                    1.0, "ordinal_shift", status,
                    "shared_start_date" if corroborated else "shared_start_date_ordinal_only",
                    date))
    if out:
        con.executemany(
            "INSERT INTO entities.person_candidate VALUES (?,?,?,?,?,?,?,?,?,?)", out)
    print(f"  + {len(out)} ordinal-shift pair(s): {n_corroborated} corroborated by a second "
          f"signal (season-disjoint plus patronymic or roster context), "
          f"{len(out) - n_corroborated} left pending for review")



def _fold_name(text: str | None) -> str:
    """A looser key than `_name_key`, for COMPARING two printings of a name:
    pre-reform letter pairs, hard/soft signs and doubled letters are all
    things one volume prints one way and the next another (Софія/Софья,
    Агриппина/Агрипина, Левинсонъ/Левенсонъ). Never used to build an
    identity key -- only to decide whether two records are worth a look."""
    s = (text or "").lower()
    for a, b in (("ѳ", "ф"), ("і", "и"), ("ѣ", "е"), ("ё", "е"), ("ѵ", "и"), ("й", "и")):
        s = s.replace(a, b)
    s = re.sub(r"[ъь]", "", s)
    s = re.sub(r"[^а-яa-z]", "", s)
    return re.sub(r"(.)\1", r"\1", s)


def _keep_apart_pairs(con: duckdb.DuckDBPyConnection) -> set[frozenset]:
    """Pairs a human SPLIT and that are still two live people. Nothing
    automatic may join them again. A split whose two sides now resolve to
    one survivor was reverted on purpose and is no longer a constraint.

    Exists because `Никитинъ, Алексѣй Никитичъ` -- a Petersburg second
    violinist and a Moscow trombonist, split on 2026-10-05 -- was silently
    rejoined by `merge_duplicate_persons`, which knew nothing of the split
    (found by the 2026-10-12 audit)."""
    if not _table_exists(con, "entities", "person_merge_log"):
        return set()
    sup = {str(a): str(b) for a, b in con.execute(
        "SELECT person_id, superseded_by_person_id FROM entities.person "
        "WHERE superseded_by_person_id IS NOT NULL").fetchall()}

    def live(x: str) -> str:
        seen = set()
        while x in sup and x not in seen:
            seen.add(x)
            x = sup[x]
        return x

    out = set()
    for a, b in con.execute("SELECT person_id_1, person_id_2 FROM entities.person_merge_log "
                            "WHERE status = 'split_manual'").fetchall():
        la, lb = live(str(a)), live(str(b))
        if la != lb:
            out.add(frozenset((la, lb)))
    return out


def build_shared_start_candidates(con: duckdb.DuckDBPyConnection,
                                  prior_status: dict | None = None) -> None:
    """Pairs that print the same service start date under names Tier 1 and
    Tier 2 never compare.

    The 2026-10-12 audit (docs/eval/person_audit_2026-10-12/) found 298
    clusters of live people sharing a name and a printed start date. Tier 1
    wants the whole name equal; Tier 2 compares records differing in ONE
    field and both its keys hold the first name and the ordinal. Left out:
    a first-name variant (Софія/Софья), two fields varying at once, and an
    ordinal-less graduate against an ordinal-less company record (the
    Graduates lists print no patronymic). `build_ordinal_shift_candidates`
    covers only pairs whose ordinals differ.

    Emitted as candidates. A pair is marked corroborated -- and so
    auto-confirmed by `apply_tenure_corroboration` -- only when, beyond the
    shared date (RG, 2026-10-12: propose them all, auto-confirm only what
    fits the patterns):
      - the surnames are the same printing-for-printing (`_fold_name`), the
        first names within one letter, the patronymics equal or one blank;
      - no season has both in the same list;
      - and the two records FIT TOGETHER: a graduate whose company record
        starts that season or the next, or a short record lying inside or
        beside the seasons of a longer one in the same list;
      - and nothing else in the pair's cluster disagrees (a second
        patronymic, a same-list overlap, a differing surname).
    Everything else waits for a human with `shared_start_date_needs_review`.
    """
    seasons = [r[0] for r in con.execute(
        "SELECT DISTINCT season FROM raw.source_pages WHERE season IS NOT NULL ORDER BY 1").fetchall()]
    si = {s: i for i, s in enumerate(seasons)}
    rows = con.execute("""
        SELECT p.person_id, p.canonical_family_name, coalesce(p.canonical_first_name, ''),
               coalesce(p.canonical_patronymic, ''), p.display_name,
               sp.season, coalesce(sp.city, ''), sp.entity_type, s.start_date_undate
        FROM entities.person p
        JOIN entities.person_link pl ON pl.person_id = p.person_id
        JOIN raw.person_entry pe ON pe.entry_id = pl.entry_id
        JOIN raw.source_pages sp ON sp.page_id = pe.page_id
        LEFT JOIN raw.person_entry_service s ON s.entry_id = pe.entry_id
        WHERE p.superseded_by_person_id IS NULL AND p.canonical_family_name IS NOT NULL
          AND sp.season IS NOT NULL
    """).fetchall()
    info: dict = {}
    for pid, fam, first, pat, disp, season, city, etype, sd in rows:
        e = info.setdefault(str(pid), {
            "fam": _fold_name(fam), "first": _fold_name(first.split()[0] if first.split() else ""),
            "pat": _fold_name(pat), "disp": disp, "lists": defaultdict(set), "starts": set()})
        e["lists"][(city, etype)].add(si[season])
        if sd:
            e["starts"].add(sd)

    def company(e: dict) -> dict:
        return {k: v for k, v in e["lists"].items() if k[1] != "Graduates"}

    def overlap(a: dict, b: dict) -> bool:
        ca, cb = company(a), company(b)
        return any(ca[k] & cb[k] for k in set(ca) & set(cb))

    def pat_ok(a: dict, b: dict) -> bool:
        return (not a["pat"] or not b["pat"] or a["pat"] == b["pat"]
                or _levenshtein(a["pat"], b["pat"]) <= 2)

    def fits(a: dict, b: dict) -> bool:
        ca, cb = company(a), company(b)
        if not ca or not cb:                      # one side is a graduate only
            g, c = (a, b) if not ca else (b, a)
            cc = company(c)
            if not cc or company(g):
                return False
            grad = max(s for v in g["lists"].values() for s in v)
            first_company = min(s for v in cc.values() for s in v)
            return first_company - grad in (0, 1)
        small, big = (ca, cb) if sum(map(len, ca.values())) <= sum(map(len, cb.values())) else (cb, ca)
        if not set(small) <= set(big):            # a second post in another list: a human's call
            return False
        return all(min(big[k]) - 1 <= s <= max(big[k]) + 1 for k, ss in small.items() for s in ss)

    by_start: dict = defaultdict(list)
    for pid, e in info.items():
        for sd in e["starts"]:
            by_start[sd].append(pid)
    raw_pairs: dict = {}
    for sd, pids in by_start.items():
        for i in range(len(pids)):
            for j in range(i + 1, len(pids)):
                a, b = info[pids[i]], info[pids[j]]
                d = 0 if a["fam"] == b["fam"] else _levenshtein(a["fam"], b["fam"])
                if d > 2 or (d and min(len(a["fam"]), len(b["fam"])) < 5):
                    continue
                if a["first"] and b["first"] and a["first"] != b["first"] \
                        and _levenshtein(a["first"], b["first"]) > 1:
                    continue
                if not pat_ok(a, b):
                    continue
                key = (pids[i], pids[j]) if pids[i] < pids[j] else (pids[j], pids[i])
                raw_pairs.setdefault(key, sd)

    already = {frozenset((str(a), str(b))) for a, b in con.execute(
        "SELECT person_id_1, person_id_2 FROM entities.person_candidate").fetchall()}
    decided = {frozenset((str(a), str(b))) for a, b in con.execute(
        "SELECT person_id_1, person_id_2 FROM entities.person_merge_log "
        "WHERE status = 'rejected'").fetchall()} if _table_exists(con, "entities", "person_merge_log") else set()
    apart = _keep_apart_pairs(con)

    # A cluster is only as good as its worst pair: `Хасперъ, Михаилъ` the
    # graduate shares a start date with Михаилъ Павловичъ AND Михаилъ Ивановичъ.
    parent: dict = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in raw_pairs:
        parent[find(a)] = find(b)
    members: dict = defaultdict(list)
    for x in list(parent):
        members[find(x)].append(x)
    clean_cluster: dict = {}
    for root, mem in members.items():
        ok = True
        for i in range(len(mem)):
            for j in range(i + 1, len(mem)):
                a, b = info[mem[i]], info[mem[j]]
                if a["fam"] != b["fam"] or not pat_ok(a, b) or overlap(a, b) \
                        or frozenset((mem[i], mem[j])) in apart or frozenset((mem[i], mem[j])) in decided:
                    ok = False
        clean_cluster[root] = ok

    prior_status = prior_status or {}
    out, n_ok = [], 0
    for (a, b), sd in raw_pairs.items():
        pair = frozenset((a, b))
        if pair in already or pair in decided or pair in apart:
            continue
        ea, eb = info[a], info[b]
        corroborated = bool(
            clean_cluster[find(a)] and ea["fam"] == eb["fam"]
            and ea["first"] and eb["first"] and not overlap(ea, eb) and fits(ea, eb))
        n_ok += corroborated
        cid = uuid.uuid5(NAMESPACE, f"shared_start:{a}|{b}")
        status = prior_status.get(str(cid), "pending")
        out.append((str(cid), a, b, ea["disp"], eb["disp"], 1.0, "name_variant_shared_start", status,
                    "shared_start_date" if corroborated else "shared_start_date_needs_review", sd))
    # Graduates with no shared-date partner. Either the class has NO printed
    # start date (the Moscow lists often give none), or the Graduates list and
    # the company list print different days: the Petersburg classes of 1897
    # and 1898 leave school "съ 1-го мая" and stand in the company list "съ
    # 1 іюня" -- Фокинъ, Егорова and Обуховъ among them. There is no shared
    # date to find, so the nearest thing is asked for instead: the same name,
    # a company record that first appears that season or the next, and a
    # start date in the year the class left school. Never auto-confirmed --
    # there is no second independent signal here, only a consistent story.
    by_fam: dict = defaultdict(list)
    for pid, e in info.items():
        by_fam[e["fam"]].append(pid)
    n_grad = 0
    paired = {x for pair in raw_pairs for x in pair}
    for g, eg in info.items():
        if company(eg) or not eg["first"] or g in paired:
            continue
        grad = max(x for v in eg["lists"].values() for x in v)
        year = str(int(seasons[grad][:4]) + 1)
        for c in by_fam[eg["fam"]]:
            ec = info[c]
            cc = company(ec)
            if c == g or not cc or ("", "Graduates") in ec["lists"] or not ec["first"]:
                continue
            if ec["first"] != eg["first"] and _levenshtein(ec["first"], eg["first"]) > 1:
                continue
            if min(x for v in cc.values() for x in v) - grad not in (0, 1):
                continue
            if not any(d[:4] == year for d in ec["starts"]):
                continue
            pair = frozenset((g, c))
            if pair in already or pair in decided or pair in apart:
                continue
            a, b = (g, c) if g < c else (c, g)
            cid = uuid.uuid5(NAMESPACE, f"graduate_year_match:{a}|{b}")
            out.append((str(cid), a, b, info[a]["disp"], info[b]["disp"], 1.0, "graduate_year_match",
                        prior_status.get(str(cid), "pending"), "start_year_matches_graduation", year))
            n_grad += 1
    if out:
        con.executemany(
            "INSERT INTO entities.person_candidate VALUES (?,?,?,?,?,?,?,?,?,?)", out)
    print(f"  + {len(out) - n_grad} shared-start-date pair(s) Tier 2 never compares: {n_ok} fit together and "
          f"are corroborated, {len(out) - n_grad - n_ok} left pending for review; "
          f"+ {n_grad} graduate(s) with no shared date matched to a company record by name and year, all pending")


def apply_tenure_corroboration(con: duckdb.DuckDBPyConnection) -> None:
    """Auto-confirms (without individual human sign-off) any still-pending
    pair whose tenure_signal is 'shared_start_date' -- an explicit,
    deliberate exception to this pipeline's usual never-auto-merge rule for
    Tier 2, made because the shared-start-date signal is strong enough that
    the researcher chose to trust it directly. Kept as its own status value
    ('confirmed_tenure') rather than reusing 'confirmed' so the audit trail
    always shows whether a merge came from this rule or an explicit human
    Yes (docs/research_dataset.md)."""
    con.execute("""
        UPDATE entities.person_candidate
        SET status = 'confirmed_tenure'
        WHERE status = 'pending' AND tenure_signal = 'shared_start_date'
    """)
    n_confirmed = con.execute(
        "SELECT count(*) FROM entities.person_candidate WHERE status = 'confirmed_tenure'"
    ).fetchone()[0]
    n_pending = con.execute(
        "SELECT count(*) FROM entities.person_candidate WHERE status = 'pending'"
    ).fetchone()[0]
    print(f"entities.person_candidate: {n_confirmed} pairs auto-confirmed via shared service-start "
          f"date (tenure corroboration); {n_pending} remain pending for human review")


def reconcile_person_merges(con: duckdb.DuckDBPyConnection) -> int:
    """Turns a confirmed/confirmed_tenure/confirmed_wikidata decision into
    an actual merge -- not just a status flag -- by setting
    entities.person.superseded_by_person_id. Does NOT itself repoint
    entities.person_link (see _repoint_all_superseded, called once at the
    very end of main(), for why that has to be a separate, full-chain
    pass rather than done per-decision here).

    Uses union-find rather than resolving each pair in isolation: a person
    can appear in more than one confirmed pair (e.g. three printed spelling
    variants of one patronymic cross-match pairwise -- A-B, A-C, B-C -- all
    three seen in the real data) and naive pairwise merging would pick a
    different, inconsistent survivor depending on row order. The survivor
    of each connected component is always its lexicographically smallest
    person_id -- arbitrary, like the old single-pair rule, but now actually
    stable across reruns regardless of which id a given row lists first.

    Returns the number of person records absorbed this call. main() calls
    this in a loop to a fixed point (0 returned): once a person is absorbed
    they drop out of build_person_tier2_candidates's blocking pool entirely
    (WHERE superseded_by_person_id IS NULL), so any OTHER still-pending pair
    that happened to involve them would otherwise be silently lost instead
    of being regenerated against their new survivor on the next pass.
    """
    pairs = con.execute("""
        SELECT person_id_1, person_id_2 FROM entities.person_candidate
        WHERE status IN ('confirmed', 'confirmed_tenure', 'confirmed_wikidata')
    """).fetchall()
    if not pairs:
        return 0

    parent: dict[str, str] = {}
    # Survivor order (2026-11-12, #163): a live record before a tombstone, then the
    # record attested earliest, then the lowest id. Lowest-id-only let a person minted
    # from a new season's entry retire a long-standing record (1911-12: Потанинъ
    # 79c28bf6 -> 41af3aff), orphaning every curated decision keyed to it. Existing
    # merges are unchanged: each old component has exactly one live record.
    _rank = {str(pid): (0 if sup is None else 1, first or "9999", str(pid)) for pid, sup, first in con.execute(
        "SELECT person_id, superseded_by_person_id, first_attested_season FROM entities.person").fetchall()}

    def _key(x: str) -> tuple:
        return _rank.get(x, (1, "9999", x))

    def find(x: str) -> str:
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: str, b: str) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            root, child = (ra, rb) if _key(ra) < _key(rb) else (rb, ra)
            parent[child] = root

    for id1, id2 in pairs:
        union(str(id1), str(id2))

    absorbed = {node: find(node) for node in parent if find(node) != node}
    if not absorbed:
        return 0

    con.executemany("""
        UPDATE entities.person SET superseded_by_person_id = ?
        WHERE person_id = ? AND superseded_by_person_id IS NULL
    """, [(root, absorbed_id) for absorbed_id, root in absorbed.items()])

    print(f"entities.person: {len(absorbed)} person record(s) merged into "
          f"{len(set(absorbed.values()))} surviving record(s)")
    return len(absorbed)


def _repoint_all_superseded(con: duckdb.DuckDBPyConnection) -> None:
    """Repoints entities.person_link -- and recomputes attested season
    ranges -- from the FULL superseded_by_person_id chain currently in
    entities.person, not just the pairs reconcile_person_merges saw during
    this run's own Tier 2 loop. Necessary because build_person_tier1
    rebuilds person_link from scratch every run purely from each row's own
    tier1 cluster, with no knowledge of any later Tier 2/tenure/Wikidata
    merge -- and once a person is absorbed, they drop out of Tier 2's
    blocking pool entirely, so a merge decided in an EARLIER run can never
    be rediscovered as a candidate pair again to re-trigger a per-decision
    repoint. Confirmed as a real, not theoretical, bug: building
    research.person_appearance's FK against research.person (only
    non-superseded rows) failed with 3,024 person_link rows still pointing
    at an already-superseded person, entirely because of an unrelated
    rerun of this script for Work normalization silently resetting their
    repointing. Idempotent -- safe to call every run whether or not
    anything changed this time.
    """
    con.execute("""
        CREATE OR REPLACE TEMP TABLE _final_survivor AS
        WITH RECURSIVE chain(person_id, final_id) AS (
            SELECT person_id, person_id FROM entities.person WHERE superseded_by_person_id IS NULL
            UNION ALL
            SELECT p.person_id, c.final_id
            FROM entities.person p
            JOIN chain c ON p.superseded_by_person_id = c.person_id
        )
        SELECT * FROM chain
    """)
    con.execute("""
        UPDATE entities.person_link pl
        SET person_id = fs.final_id
        FROM _final_survivor fs
        WHERE pl.person_id = fs.person_id AND pl.person_id != fs.final_id
    """)
    con.execute("""
        UPDATE entities.person p
        SET first_attested_season = seasons.first_season,
            last_attested_season = seasons.last_season
        FROM (
            SELECT pl.person_id, min(sp.season) AS first_season, max(sp.season) AS last_season
            FROM entities.person_link pl
            JOIN raw.person_entry r ON r.entry_id = pl.entry_id
            JOIN raw.source_pages sp ON sp.page_id = r.page_id
            WHERE sp.season IS NOT NULL
            GROUP BY pl.person_id
        ) AS seasons
        WHERE p.person_id = seasons.person_id
    """)
    # Other tables that hold a roster person_id must follow a merge too.
    # build_research_model.py stops the build if a production credit points
    # at no research.person, and a merge whose survivor is picked by id
    # order (every automatic one) can tombstone the linked record.
    for table, col in (("production_credit_link", "person_id"),
                       ("creator_person", "proposed_roster_person_id")):
        if _table_exists(con, "entities", table):
            con.execute(f"""
                UPDATE entities.{table} t SET {col} = fs.final_id
                FROM _final_survivor fs
                WHERE t.{col} = fs.person_id AND fs.person_id != fs.final_id
            """)
    con.execute("DROP TABLE _final_survivor")

    n_stale = con.execute("""
        SELECT count(*) FROM entities.person_link pl
        JOIN entities.person p ON p.person_id = pl.person_id
        WHERE p.superseded_by_person_id IS NOT NULL
    """).fetchone()[0]
    print(f"entities.person_link: full-chain repoint complete "
          f"({n_stale} rows still pointing at a superseded person -- should always be 0)")


def _refresh_canonical_fields(con: duckdb.DuckDBPyConnection) -> None:
    """Recomputes every LIVE person's display_name/canonical_*/ordinal_suffix/
    tier1_key from their full CURRENT entry set, via _canonicalize_person --
    the same majority-vote logic build_person_tier1 uses when a person is
    first formed. Must run after _repoint_all_superseded (needs the fully
    resolved person_link) and covers every live person, not just ones this
    run touched: a survivor's canonical fields are only ever computed once,
    at whatever moment build_person_tier1 first forms its cluster, and nothing
    previously recomputed them afterward when Tier 2/tenure/Wikidata merging
    later absorbed more entries into that same survivor -- confirmed as a
    real, not theoretical, gap: a person whose original 2-entry cluster
    happened to include a garbled 1-vote spelling ended up permanently
    displaying it, even after this same run's Tier 2 pass correctly merged
    in the 17 entries agreeing on the real spelling, because nothing had ever
    told entities.person to look again. Idempotent and cheap enough to run
    unconditionally every time: querying and grouping ~20k rows plus one
    UPDATE per live person, not the O(n^2) cost Tier 2 has to worry about.
    """
    rows = con.execute("""
        SELECT pl.person_id, ae.family_name_clean, ae.first_name_clean, ae.patronymic_clean, sp.season
        FROM entities.person_link pl
        JOIN raw.person_entry r ON r.entry_id = pl.entry_id
        JOIN analysis.person_entry ae ON ae.entry_id = pl.entry_id
        JOIN raw.source_pages sp ON sp.page_id = r.page_id
        WHERE ae.family_name_clean IS NOT NULL AND trim(ae.family_name_clean) <> ''
    """).fetchall()

    by_person: dict[str, list[tuple]] = defaultdict(list)
    for person_id, family_clean, first_clean, patronymic_clean, season in rows:
        base, ordinal = _split_ordinal(family_clean)
        by_person[str(person_id)].append((None, base, ordinal, first_clean, patronymic_clean, season))

    updated = 0
    for person_id, members in by_person.items():
        (_, display_name, base, first_name, patronymic, ordinal,
         first_season, last_season, tier1_key, _) = _canonicalize_person(person_id, members)
        con.execute("""
            UPDATE entities.person
            SET display_name = ?, canonical_family_name = ?, canonical_first_name = ?,
                canonical_patronymic = ?, ordinal_suffix = ?, tier1_key = ?
            WHERE person_id = ?
              AND (display_name, canonical_family_name, canonical_first_name,
                   canonical_patronymic, ordinal_suffix, tier1_key)
                  IS DISTINCT FROM (?, ?, ?, ?, ?, ?)
        """, [display_name, base, first_name, patronymic, ordinal, tier1_key, person_id,
              display_name, base, first_name, patronymic, ordinal, tier1_key])
        updated += 1

    print(f"entities.person: canonical fields refreshed for {updated} live person(s) "
          f"from their current full entry set")


def merge_duplicate_persons(con: duckdb.DuckDBPyConnection) -> int:
    """Merges any group of currently-LIVE persons that share the same
    normalized (family, first, patronymic) -- deliberately NOT including
    ordinal_suffix, unlike Tier 1's own tier1_key: RG confirmed this
    session that a bare positional ordinal ("1-я"/"2-й") is a per-season
    label reflecting how many same-named colleagues were on that season's
    roster, not a stable personal identifier, so two records for the same
    person can legitimately show different ordinals in different years
    (already the basis of this session's #38 Pass 2, 229 BalletArtists
    merges). tier1_key-exact matching alone therefore structurally cannot
    catch this whole class of duplicate.

    Exists because of a structural gap the 2026-08-21 person_id-continuity
    fix (#41) introduced: build_person_tier1 now freezes an existing
    person's entry membership across reruns rather than re-clustering by
    name every time (the whole point -- it's what makes person_id survive a
    matching-logic improvement). But that means two people correctly
    assigned DIFFERENT person_ids under an earlier, dirtier version of the
    data can end up with the identical clean name after a downstream fix
    (e.g. #43's Pattern C extension) and never get reunited on their own --
    Tier 2's own candidate search also explicitly skips exact
    (edit-distance-0) matches, on the assumption Tier 1 always catches
    those. Confirmed as a real, not theoretical, gap: "Дягилевъ, Сергѣй
    Павловичъ" (Sergei Diaghilev) sitting as two separate records with
    matching role, rank, and exact start date.

    Three safety gates, all required before auto-merging a group:
    1. every member must share at least one entity_type in common with
       every other member (the group's full intersection is non-empty) --
       NOT that each member's own type set is identical, which turned out
       to wrongly exclude 25 of an initial 38 flagged cases: a person whose
       linked entries already span two types (e.g. a school Graduates
       record plus a BalletArtists career, already combined into one
       person_id by an earlier Tier 1 pass) is exactly as strong a match as
       a person recorded under one type alone, once corroborated by gate 3
       below. A shared name across FULLY disjoint roles (no type in common
       at all -- e.g. Musicians vs. ProductionTeam with no overlap) is
       still much weaker evidence, since a real person legitimately holding
       two roles is a confirmed, recurring pattern this session (#38, #40)
       but so is a common name coincidentally appearing in two unrelated
       rosters. Left for human review, not silently merged or dropped.
    2. no season+city overlap among any pair of members -- the same safety
       check #38's Pass 2 used throughout: two people simultaneously active
       under the same name in the same season/city are a real conflict
       (two different same-named colleagues), not an ordinal variant of one
       person, and must never be auto-merged.
    3. at least one exact shared service start_date_undate somewhere across
       the group (RG, 2026-08-21) -- the same positive-corroboration bar
       Tier 2's own apply_tenure_corroboration already requires before
       auto-confirming a candidate pair ('shared_start_date', not just
       'no_date_data'/'conflicting_dates'). Matching name plus no
       season/city conflict rules out the most obvious failure mode, but
       isn't by itself positive evidence these ARE the same person --a
       real historical fact repeated verbatim in every edition (an exact
       service-start date) is.
    """
    rows = con.execute("""
        SELECT p.person_id, p.canonical_family_name, p.canonical_first_name, p.canonical_patronymic,
               list(DISTINCT pe.entity_type) AS entity_types,
               list(DISTINCT [sp.season, sp.city]) AS season_cities,
               list(DISTINCT pes.start_date_undate) FILTER (pes.start_date_undate IS NOT NULL) AS start_dates
        FROM entities.person p
        JOIN entities.person_link pl ON pl.person_id = p.person_id
        JOIN raw.person_entry pe ON pe.entry_id = pl.entry_id
        JOIN raw.source_pages sp ON sp.page_id = pe.page_id
        LEFT JOIN raw.person_entry_service pes ON pes.entry_id = pe.entry_id
        WHERE p.superseded_by_person_id IS NULL
        GROUP BY p.person_id, p.canonical_family_name, p.canonical_first_name, p.canonical_patronymic
    """).fetchall()

    by_key: dict[tuple, list[tuple]] = defaultdict(list)
    for person_id, family, first, patronymic, entity_types, season_cities, start_dates in rows:
        # A key with no first_name at all (bare family_name only) is far
        # weaker evidence than one with a real first_name present --
        # excluded rather than risk merging two different people who share
        # only a common surname.
        if not first or not first.strip():
            continue
        key = (_name_key(family), _name_key(first), _name_key(patronymic))
        by_key[key].append((
            str(person_id), frozenset(entity_types),
            frozenset(tuple(sc) for sc in season_cities),
            frozenset(start_dates or []),
        ))

    # Pairwise, not group-wide (2026-10-12). The gates used to be satisfied
    # by ANY two members of a same-name group: one shared start date
    # somewhere, one entity type common to all. A new 1910-11 Moscow row for
    # the trombonist `Никитинъ, Алексѣй Никитичъ` shared a date with the
    # trombonist's record, and the Petersburg violinist of the same name --
    # deliberately split off on 2026-10-05, listed in the same three seasons
    # in another city -- was carried into the merge with them. Now two
    # records join only if THEY share a list type and a start date; a group
    # is refused if any two of its members overlap in a season and city, or
    # were split apart by hand. And every merge is logged: these used to
    # leave no trace in person_merge_log at all.
    apart = _keep_apart_pairs(con)
    display = {str(pid): d for pid, d in con.execute(
        "SELECT person_id, display_name FROM entities.person").fetchall()}
    absorbed: dict[str, str] = {}
    log_rows: list[tuple] = []
    n_cross_type_skipped = 0
    n_overlap_skipped = 0
    n_no_shared_date_skipped = 0
    n_kept_apart = 0
    for key, members in by_key.items():
        if len(members) < 2:
            continue
        parent = {m[0]: m[0] for m in members}

        def find(x: str) -> str:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        any_type = any_date = False
        shared: dict[frozenset, str] = {}
        for i in range(len(members)):
            for j in range(i + 1, len(members)):
                mi, mj = members[i], members[j]
                if mi[1] & mj[1]:
                    any_type = True
                    dates = mi[3] & mj[3]
                    if dates:
                        any_date = True
                        shared[frozenset((mi[0], mj[0]))] = sorted(dates)[0]
                        parent[find(mi[0])] = find(mj[0])
        comps: dict[str, list] = defaultdict(list)
        for m in members:
            comps[find(m[0])].append(m)
        merged_any = False
        for comp in comps.values():
            if len(comp) < 2:
                continue
            ids = sorted(m[0] for m in comp)
            if any(comp[i][2] & comp[j][2] for i in range(len(comp)) for j in range(i + 1, len(comp))):
                n_overlap_skipped += 1
                continue
            if any(frozenset((x, y)) in apart for x in ids for y in ids if x < y):
                n_kept_apart += 1
                continue
            # Keep the record attested earliest (then the lowest id): a new season's
            # entries are first minted as fresh persons, and keeping ids[0] let a
            # random new id retire a long-standing person, orphaning every curated
            # decision keyed to it (1911-12, #163: Аниханова 48434a09 -> 1e13bece).
            first_seen = {m[0]: min((sc[0] for sc in m[2] if sc[0]), default="9999") for m in comp}
            ids = sorted(ids, key=lambda x: (first_seen[x], x))
            survivor = ids[0]
            for loser in ids[1:]:
                absorbed[loser] = survivor
                date = next((d for pair, d in shared.items() if loser in pair), None)
                log_rows.append((str(uuid.uuid4()), survivor, loser, display.get(survivor), display.get(loser),
                                 1.0, "same_name", "confirmed_duplicate", "shared_start_date", date))
            merged_any = True
        if not merged_any:
            if not any_type:
                n_cross_type_skipped += 1
            elif not any_date:
                n_no_shared_date_skipped += 1

    if absorbed:
        con.executemany(
            "UPDATE entities.person SET superseded_by_person_id = ? WHERE person_id = ?",
            [(root, loser) for loser, root in absorbed.items()],
        )
        con.executemany("INSERT INTO entities.person_merge_log VALUES (?,?,?,?,?,?,?,?,?,?)", log_rows)
    print(f"entities.person: {len(absorbed)} duplicate record(s) merged into "
          f"{len(set(absorbed.values()))} surviving record(s) "
          f"({n_cross_type_skipped} cross-entity-type, {n_overlap_skipped} "
          f"season/city-overlap, {n_no_shared_date_skipped} no-shared-date and "
          f"{n_kept_apart} split-by-hand matches left alone)")
    return len(absorbed)


def _ensure_person_merge_log(con: duckdb.DuckDBPyConnection) -> None:
    """A permanent, append-only decision ledger -- deliberately separate
    from entities.person_candidate, which is a LIVE working set of
    comparisons among currently-active (non-superseded) people and gets
    rebuilt from scratch every Tier 2 iteration/rerun. The moment a person
    is absorbed by a merge they drop out of that live set entirely (correct
    -- they're resolved), which means the exact evidence a merge was based
    on (similarity score, matched tenure date) would become unrecoverable
    the instant a later iteration or rerun regenerates the table, unless
    it's copied somewhere that never gets dropped. CREATE TABLE IF NOT
    EXISTS (not OR REPLACE) and no FK into entities.person -- person gets
    recreated every Tier 1 run, and this ledger must survive that."""
    con.execute("""
        CREATE TABLE IF NOT EXISTS entities.person_merge_log (
            candidate_id UUID PRIMARY KEY,
            person_id_1 UUID,
            person_id_2 UUID,
            display_1 VARCHAR,
            display_2 VARCHAR,
            similarity_score DOUBLE,
            match_reason VARCHAR,
            status VARCHAR,
            tenure_signal VARCHAR,
            tenure_evidence VARCHAR
        )
    """)


def _log_decided_candidates(con: duckdb.DuckDBPyConnection) -> None:
    """Copies any newly-decided (non-pending) row from the live
    person_candidate table into the permanent log, skipping candidate_ids
    already logged. candidate_id is deterministic (uuid5 of the sorted
    person_id pair, see build_person_tier2_candidates), so this is safe to
    call repeatedly across iterations and reruns without ever duplicating
    a log entry."""
    con.execute("""
        INSERT INTO entities.person_merge_log
        SELECT candidate_id, person_id_1, person_id_2, display_1, display_2,
               similarity_score, match_reason, status, tenure_signal, tenure_evidence
        FROM entities.person_candidate
        WHERE status != 'pending'
          AND candidate_id NOT IN (SELECT candidate_id FROM entities.person_merge_log)
    """)


def export_person_review_queue(con: duckdb.DuckDBPyConnection, out_path: Path) -> None:
    """Sheets-ready review queue (docs/research_dataset.md's non-coder
    interface): one row per pending candidate pair, a blank decision column
    the researcher fills in with Yes/No/Unsure. Re-import with
    apply_person_merges() after review. Includes the tenure_signal/evidence
    columns so the researcher can see why a pair landed in the hard
    (non-auto-confirmable) bucket -- conflicting dates vs. no date data at
    all are very different situations to review."""
    import csv as csv_module

    rows = con.execute("""
        SELECT candidate_id, display_1, display_2, similarity_score, match_reason,
               tenure_signal, tenure_evidence
        FROM entities.person_candidate WHERE status = 'pending'
        ORDER BY match_reason, similarity_score DESC
    """).fetchall()

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv_module.writer(f)
        w.writerow(["candidate_id", "person_1", "person_2", "similarity", "reason",
                    "tenure_signal", "tenure_evidence", "decision (Yes/No/Unsure)"])
        for candidate_id, d1, d2, score, reason, tsig, tev in rows:
            w.writerow([candidate_id, d1, d2, f"{score:.2f}", reason, tsig, tev or "", ""])
    print(f"{len(rows)} pending candidates -> {out_path} (utf-8-sig, ready for Sheets/Excel import)")


def export_tenure_audit(con: duckdb.DuckDBPyConnection, out_path: Path) -> None:
    """Full list of every pair auto-confirmed by apply_tenure_corroboration,
    for the researcher to spot-check the rule itself -- not to collect a
    decision (these are already applied/merged). Reads from the permanent
    person_merge_log, not the live person_candidate table: by the time this
    runs, later Tier 2 iterations may already have rebuilt person_candidate
    without these rows (their people are no longer in the active blocking
    pool once absorbed) -- the log is the only place this history survives."""
    import csv as csv_module

    rows = con.execute("""
        SELECT candidate_id, display_1, display_2, similarity_score, match_reason, tenure_evidence
        FROM entities.person_merge_log WHERE status = 'confirmed_tenure'
        ORDER BY match_reason, similarity_score DESC
    """).fetchall()

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv_module.writer(f)
        w.writerow(["candidate_id", "person_1", "person_2", "similarity", "name_match_reason",
                    "shared_service_start_date", "auto_accept_reason"])
        for candidate_id, d1, d2, score, reason, evidence in rows:
            w.writerow([candidate_id, d1, d2, f"{score:.2f}", reason, evidence,
                        "shared exact printed service-start date"])
    print(f"{len(rows)} tenure-auto-confirmed pairs -> {out_path} (utf-8-sig, for spot-check review)")


def apply_person_merges(con: duckdb.DuckDBPyConnection, decisions_path: Path) -> None:
    """Reads a reviewed copy of the export above (decision column filled in)
    and records confirmed/rejected decisions on entities.person_candidate.
    Does not itself apply the merge -- reconcile_person_merges() does that
    for every confirmed pair (this function's and apply_tenure_corroboration's
    alike) right after, unconditionally, every pipeline run."""
    import csv as csv_module

    decisions = list(csv_module.DictReader(open(decisions_path, encoding="utf-8-sig")))
    n_confirmed = n_rejected = 0
    for row in decisions:
        decision = row["decision (Yes/No/Unsure)"].strip().lower()
        if decision not in ("yes", "no"):
            continue
        status = "confirmed" if decision == "yes" else "rejected"
        con.execute(
            "UPDATE entities.person_candidate SET status = ? WHERE candidate_id = ?",
            [status, row["candidate_id"]],
        )
        if decision == "yes":
            n_confirmed += 1
        else:
            n_rejected += 1

    print(f"recorded {n_confirmed} confirmed, {n_rejected} rejected, "
          f"from {len(decisions)} reviewed rows")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True, type=Path)
    ap.add_argument("--export-review-queue", type=Path, default=None,
                     help="write the pending Tier 2 candidate review queue to this CSV path")
    ap.add_argument("--apply-decisions", type=Path, default=None,
                     help="apply a reviewed copy of the review queue CSV (decision column filled in)")
    ap.add_argument("--export-tenure-audit", type=Path, default=None,
                     help="write the tenure-auto-confirmed pairs to this CSV for spot-check review")
    ap.add_argument("--export-work-genre-review", type=Path, default=None,
                     help="write titles split across >1 real genre to this CSV for human review")
    args = ap.parse_args()

    con = duckdb.connect(str(args.db))
    con.execute("CREATE SCHEMA IF NOT EXISTS entities")
    _ensure_person_merge_log(con)

    build_theater(con)
    build_work(con)
    candidate_status = _snapshot_person_candidate_status(con)
    build_person_tier1(con)

    # Looped to a fixed point rather than run once: reconcile_person_merges
    # absorbs people out of the active pool, and build_person_tier2_candidates
    # only ever compares currently-active people. Without looping, a still-
    # pending pair whose OTHER member gets absorbed by an unrelated merge
    # this same run would silently vanish instead of being regenerated
    # against its new survivor -- confirmed against the real data (11 of the
    # first pass's 51 pending pairs pointed at an already-superseded person).
    # Monotonic (absorbed people never come back), so this always terminates;
    # the cap is just a sanity backstop against a future logic bug looping.
    MAX_TIER2_ITERATIONS = 10
    decisions_applied = False
    for iteration in range(1, MAX_TIER2_ITERATIONS + 1):
        build_person_tier2_candidates(con, candidate_status)
        _annotate_tenure_signal(con)
        # After the tenure annotation, so it cannot overwrite the signal
        # these rows set for themselves.
        build_ordinal_shift_candidates(con, candidate_status)
        build_shared_start_candidates(con, candidate_status)
        apply_tenure_corroboration(con)
        if args.apply_decisions and not decisions_applied:
            apply_person_merges(con, args.apply_decisions)
            decisions_applied = True
        _log_decided_candidates(con)
        n_merged = reconcile_person_merges(con)
        candidate_status = _snapshot_person_candidate_status(con)
        if not n_merged:
            break
    else:
        print(f"  WARNING: person-merge reconciliation did not reach a fixed point "
              f"after {MAX_TIER2_ITERATIONS} iterations -- investigate before trusting "
              f"entities.person_candidate")

    _repoint_all_superseded(con)
    _refresh_canonical_fields(con)

    # Looped to a fixed point for the same reason Tier 2 is above: merging
    # one group can occasionally make another group's members newly
    # eligible (a season/city overlap involving an absorbed loser
    # disappears once that loser's entries move to the survivor). Bounded
    # the same way -- monotonic, so it always terminates; the cap is a
    # sanity backstop, not an expected ceiling.
    for iteration in range(1, MAX_TIER2_ITERATIONS + 1):
        n_dup_merged = merge_duplicate_persons(con)
        if not n_dup_merged:
            break
        _repoint_all_superseded(con)
        _refresh_canonical_fields(con)
    else:
        print(f"  WARNING: duplicate-person merging did not reach a fixed point "
              f"after {MAX_TIER2_ITERATIONS} iterations -- investigate before trusting "
              f"entities.person")

    if args.export_review_queue:
        export_person_review_queue(con, args.export_review_queue)
    if args.export_tenure_audit:
        export_tenure_audit(con, args.export_tenure_audit)
    if args.export_work_genre_review:
        export_work_genre_review_queue(con, args.export_work_genre_review)

    con.close()
    print(f"\nentities schema updated in {args.db}")


if __name__ == "__main__":
    main()
