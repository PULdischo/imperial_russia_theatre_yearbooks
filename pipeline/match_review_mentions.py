"""Closed-vocabulary mention matching over the Season Review ballet text.

RG, 2026-10-07: *"there will be very few mentions of people who don't exist
elsewhere in the Yearbooks."* That is what makes this tractable without NER --
the population is closed, so matching against the project's own dictionaries
reaches nearly all mentions. Design and measurements: docs/season_reviews_fields.md
Part 2. Scope is the Ballet reviews; opera is deferred (RG, same day).

**Forms are GENERATED from the dictionary, not stemmed from the text.** Every
canonical surname is expanded into its plausible declined forms, folded, and
indexed; matching is then an exact lookup. Stemming arbitrary tokens was tried
in the exploratory pass and fails in both directions -- a 4-character floor
silently dropped `Дочь`->доч and `Донъ`->дон (losing the first words of
«Дочь фараона» and «Донъ-Кихотъ»), while a noun-only ending list missed every
adjectival surname (Чайковск**аго** 126x, Горск**имъ** 73x, Кшесинск**ой** 39x,
all present in `research.person`). Generation makes both classes explicit and
keeps the failure mode legible: a missed form is a missing rule, not a silent
threshold.

Two traps this corpus sets, both paid for already:

**Line breaks.** The stored text keeps the printed breaks, so a split word
arrives as `Кшесин- ской` or `Преобра- женской`. 7,173 words (3.7% of the
corpus) are split this way and ~3,000 of them are capitalised -- that is, they
are exactly the mentions this script exists to find. Reflow FIRST. A pattern
that fails across a break fails silently, indistinguishably from the name not
being there.

**Stem collisions.** Pre-reform orthography folds several letters together and
Russian surnames overlap common words. Matching is therefore restricted to
capitalised tokens, and a bare capitalised token at a sentence start is not
trusted on its own -- 36% of capitalised tokens are sentence-initial noise.
Honorific-anchored matches are reported at higher confidence than bare ones.

Honorifics govern LISTS, not single names: one `г-жи` followed by thirty
surnames. The scanner opens a list span at an honorific and keeps consuming
capitalised tokens across commas and `и`.

Roles are matched only inside `cast_list` blocks and the `Role—Performer`
em-dash construction. The role vocabulary mixes proper names (Лиза,
принцъ Шарманъ) with generic nouns (королева 53, офицеръ 55, цыганка 71), and
turned loose on running prose the generic half fires on ordinary words.

Usage:
    uv run python pipeline/match_review_mentions.py \
        --reviews-dir outputs/reviews/merged_full \
        --db outputs/full_run/imperial_theaters.duckdb \
        --out-dir outputs/reviews/mentions \
        [--seasons 1901-02,1904-05] [--limit-pages 60]
"""
from __future__ import annotations

import argparse
import itertools
import collections
import csv
import re
import unicodedata
from pathlib import Path

csv.field_size_limit(10_000_000)

# ---------------------------------------------------------------- orthography

FOLD = str.maketrans({
    "ъ": "", "ѣ": "е", "і": "и", "ѳ": "ф", "ѵ": "и", "ё": "е",
    "Ъ": "", "Ѣ": "Е", "І": "И", "Ѳ": "Ф", "Ѵ": "И", "Ё": "Е",
})
CAP = re.compile(r"^[А-ЯЀ-ЏЪѢІѲѴ]")
# A hyphen after a digit or a Roman numeral is a COMPOUND hyphen, not a
# soft line-break one: the print reads `за XLV-` / `лѣтнюю службу`, and
# joining it manufactures `XLVлѣтнюю`, which looked like a mixed-script error
# and was not one. Latin I V X L C D M never end a Russian word, so the
# lookbehind is safe.
HYPHEN_BREAK = re.compile(r"(?<![\dIVXLCDM])([^\s-])-\s+")
# A hyphenated NAME split at the line end (`Сенъ-` / `Леона`, `Вальтеръ-` / `Кюне`, `Дель-` / `Эра`, `Макарова-` / `Юнева`)
# keeps its hyphen: a lowercase letter ends the line and a capital starts the next, which a word broken mid-word never does
# (RG 2026-11-04, R5 review-name check: 11 such names had been joined as «СенъЛеона»).
COMPOUND_BREAK = re.compile(r"([а-яёѣіѳѵъь])-\s+(?=[А-ЯЁѢІѲѴ])")
WS = re.compile(r"\s+")


from review_sections import foreign_block_indices  # noqa: E402


def fold(s: str) -> str:
    """Orthography-fold and lowercase, for dictionary lookup only."""
    return unicodedata.normalize("NFC", s).translate(FOLD).lower()


def key_of(s: str) -> str:
    """The lookup key: folded, with a word-final soft sign treated as a hard one.

    The corpus prints the same surname both ways and the smoke test found this
    costing real matches -- `Легать` 19x, `Сень-Леонъ` 7x, `Мендесь` 6x, all of
    which are the `-ъ` forms set with `ь`. Pre-reform orthography is unstable by
    nature, so this is a spelling variant to absorb, not an error to flag. Only
    the FINAL sign is touched; `ь` inside a word is meaningful (Васильевъ).
    Applied symmetrically to the dictionary and the text, so it can never
    introduce a match the other side would not also admit.
    """
    f = fold(s)
    # applied per hyphen component, because the sign also ends an inner one --
    # the corpus prints both `Сень-Леонъ` and `Сенъ-Леонъ` for the same man
    return "-".join(c[:-1] if c.endswith("ь") else c for c in f.split("-"))


def reflow(text: str) -> str:
    """Rejoin words the printed line break split, then collapse whitespace."""
    return WS.sub(" ", HYPHEN_BREAK.sub(r"\1", COMPOUND_BREAK.sub(r"\1-", text))).strip()


# ------------------------------------------------ words split across blocks
# reflow() rejoins a word broken at a line end, but only inside one block. A word broken at the foot of a page
# («Темза — г-жа Фо-» / next page «нарева; Рейнъ…») or around a picture on the same page lost both halves, and a
# cast pair with them: 210 such breaks in the corpus, ~50 of them names in the ballet reviews (RG 2026-12-10:
# "Fix all, trial first"). For READING only, a block that ends in a broken word gets the rest of that word (and an
# ordinal right after it, `2-я`) appended from the next text block of the same review. The stored text is
# untouched; the fragment stays at the head of the next block, where it is lowercase and matches nothing.
# Mention offsets are into this reading text, so a mention may end past the block's own reflowed length.
# Every script that reads mention offsets against a block body must build the body with reading_text().
CONT_SOURCE_TYPES = {"paragraph", "enumerated_list", "cast_list", "verse", "other", "personnel_news"}
BROKEN_END = re.compile(r"[^\W\d_]-$")
CONT_HEAD = re.compile(r"^([а-яёѣіѳѵъьa-zà-ÿ][^\W\d_]*(?:\s+\d+-(?:я|й|ой|ая))?)")


# A block that is only a running head or a folio the reader took for text (`ЕЖЕГОДНИКЪ ИМП. Т. 1895—1896 ГГ.`,
# `— 253 —`, `16`) sits between a broken word or list and its continuation: 6 such in the ballet reviews (#168,
# 2026-12-24). It is passed over, as is a page of plates with no text at all (`Пахо-` p007 / plate p008 /
# `мова` p009: 20 words in the ballet reviews were not joined for that reason).
RUNNING_HEAD = re.compile(r"^(?:[—–-]\s*\d{1,3}\s*[—–-]|\d{1,3}|ЕЖЕГОДНИКЪ\s+ИМП\..*)$")


def next_text_blocks(reviews_dir: Path) -> dict[str, str]:
    """block_id -> the next text block of the same review: later on the page, past figures, captions and running
    heads, else the first text block of the next page that has text (a page of plates in between is passed over)."""
    by_page: dict[str, list[dict]] = collections.defaultdict(list)
    with open(reviews_dir / "review_block.csv", encoding="utf-8") as f:
        for b in csv.DictReader(f):
            by_page[b["page_id"]].append(b)
    foreign = foreign_block_ids(reviews_dir)

    def key(p: str):
        m = re.match(r"(.*)_p(\d+)$", p)
        return (m.group(1), int(m.group(2))) if m else (p, 0)

    seq: list[dict] = []
    for pid in sorted(by_page, key=key):
        seq += sorted(by_page[pid], key=lambda b: int(b["block_index"]))
    texts = [b for b in seq if b["block_type"] in CONT_SOURCE_TYPES and (b["text"] or "").strip()
             and b["block_id"] not in foreign and not RUNNING_HEAD.match(reflow(b["text"]))]
    out: dict[str, str] = {}
    for a, b in zip(texts, texts[1:]):
        (ra, na), (rb, nb) = key(a["page_id"]), key(b["page_id"])
        if ra != rb:
            continue
        # every page in between must exist and hold no text (plates), else a page is missing and nothing is joined
        if nb - na > 1 and not all(f"{ra}_p{k:03d}" in by_page for k in range(na + 1, nb)):
            continue
        out[a["block_id"]] = b["block_id"]
    return out


def cross_block_continuations(reviews_dir: Path) -> dict[str, tuple[str, str]]:
    """block_id -> (the continuation of the word its text breaks off, the block it comes from), read from the next
    text block of the same review (next_text_blocks)."""
    with open(reviews_dir / "review_block.csv", encoding="utf-8") as f:
        text = {b["block_id"]: b["text"] or "" for b in csv.DictReader(f)}
    out: dict[str, tuple[str, str]] = {}
    for a, b in next_text_blocks(reviews_dir).items():
        if not BROKEN_END.search(reflow(text[a])):
            continue
        m = CONT_HEAD.match(reflow(text[b]))
        if m:
            out[a] = (m.group(1), b)
    return out


def reading_text(raw: str, continuation: str = "") -> str:
    """reflow(raw), and if the block breaks off mid-word, the rest of that word from the next block."""
    body = reflow(raw)
    if continuation and BROKEN_END.search(body):
        body = body[:-1] + continuation
    return body


# --------------------------------------------------------- form generation

# Pre-reform masculine adjectival genitive is -аго where modern Russian has
# -ого; both are generated because the corpus prints both.
ADJ_M = ["ий", "аго", "ого", "ому", "им", "ом", "ие", "их", "ими"]
ADJ_F = ["ая", "ой", "ую", "ою", "ыя", "ых"]
POSS_M = ["", "а", "у", "ым", "ом", "е", "ы", "ых"]
POSS_F = ["а", "ой", "у", "ою", "ы"]
CONS_M = ["", "а", "у", "ом", "е", "ы"]
VOWEL_A = ["а", "ы", "е", "у"]
# A stem that ended in ь is soft and takes -я/-ю/-емъ: Гертель -> Гертеля.
SOFT_M = ["", "я", "ю", "ем", "е", "и"]
# After ц ж ч ш щ the instrumental is -емъ, never -омъ: Вальцъ -> Вальцемъ.
SIB_M = ["", "а", "у", "ем", "е", "ы"]
SIBILANT = ("ц", "ж", "ч", "ш", "щ")
# Feminine -я nouns, which is how most fairy/spirit roles are named: Фея -> Феи.
VOWEL_YA = ["я", "и", "е", "ю", "ей"]
# genuinely indeclinable in standard Russian -- but see the -и note below
INDECL_TAIL = ("о", "у", "э", "ю")


def surname_forms(canonical: str, both_genders: bool = True) -> set[str]:
    """Plausible declined forms of a surname, folded.

    Deliberately slightly over-generative: a spurious form costs a candidate in
    `candidates_n`, which context then has to disambiguate, whereas a missing
    form costs the mention outright and silently.
    """
    base = key_of(canonical)
    if not base:
        return set()
    # softness is lost by key_of (which drops the final ь), so read it first
    soft = fold(canonical).split("-")[-1].endswith("ь")
    out = {base}

    def add(stem: str, endings: list[str]) -> None:
        out.update(stem + e for e in endings)

    if base.endswith(("ский", "цкий", "ской", "цкой", "ый", "ий")):
        stem = base[:-2] if base.endswith(("ий", "ый")) else base[:-2]
        add(stem, ADJ_M)
        # The same SURNAME occurs in both genders, so a person's forms span
        # both. A WORK title does not: the opera `Дубровскій` appears as
        # `Дубровскаго`, never as `Дубровская` -- and generating the feminine
        # made that title match the dancer Дубровская, who is simply absent
        # from research.person. Callers indexing titles pass both_genders=False.
        if both_genders:
            add(stem, ADJ_F)
    elif base.endswith(("ская", "цкая", "ая")):
        add(base[:-2], ADJ_F)
        if both_genders:
            add(base[:-2], ADJ_M)
    elif base.endswith(("ова", "ева", "ина", "ына")):
        add(base[:-1], POSS_F)
        if both_genders:
            add(base[:-1], POSS_M)
    elif base.endswith(("ов", "ев", "ин", "ын")):
        add(base, POSS_M)
        if both_genders:
            add(base, POSS_F)
    elif soft:
        add(base, SOFT_M)          # Гертель -> Гертеля, Гертелемъ
    elif base.endswith(INDECL_TAIL):
        pass                       # Дриго, Петренко -- indeclinable
    elif base.endswith("и"):
        # standard Russian leaves these alone, but this corpus declines them:
        # `Гримальди` is printed `Гримальды` in the genitive
        add(base, ["", "ы"])
        add(base[:-1], ["и", "ы"])
    elif base.endswith("я"):
        add(base[:-1], VOWEL_YA)
    elif base.endswith("а"):
        add(base[:-1], VOWEL_A)
    elif base.endswith(SIBILANT):
        add(base, SIB_M)
    else:
        add(base, CONS_M)
    return {f for f in out if len(f) >= 3}


# A title that opens with an act, scene or date specification is an excerpt
# record, whether or not `excerpt_of_work_id` was ever populated for it. Issue
# #88 linked most excerpts but left some unlinked, and those unflagged rows made
# their parent's bare title ambiguous: `6 и 7 март. бал. Конекъ-Горбунокъ` and
# `2-е х. бал. Лебединое озеро` both carry excerpt_of_work_id = NULL.
EXCERPT_SHAPE = re.compile(
    r"^\s*(\d+[\s-]*(и|,)?\s*\d*\s*-?[ехя]?\s*"
    r"(д|дѣйств|действ|карт|акт|сц|х|март|январ|феврал|апрѣл|ма[яй]|"
    r"іюн|іюл|август|сентябр|октябр|ноябр|декабр)\w*\.?|"
    r"изъ\s+(бал|оп)|отрывк|сюита\s+изъ|сцена\s+изъ|"
    r"\d+-[ея]\s+(карт|д))", re.I)


# The more robust test: an inline genre abbreviation with anything before it.
# A parent work is titled `Конекъ-горбунокъ`; an excerpt record is titled
# `3-е и4-е д. бал. Конекъ-горбунокъ`. Enumerating act patterns alone missed
# that one, because `и4-е` has no space after the conjunction.
INLINE_GENRE = re.compile(r"\S.*\b(бал|оп|ком|др|феер|траг)\.\s*\S", re.I)


def excerpt_shaped(title: str) -> bool:
    t = (title or "").strip()
    return bool(EXCERPT_SHAPE.match(t) or INLINE_GENRE.match(t))


SQUASH = re.compile(r"[\s\-–—'’.]+")


def squash(s: str) -> str:
    """A title key with hyphens, spaces and dots removed.

    The print is not consistent about them and neither is the transcription:
    `Конекъ-Горбунокъ` also appears as `Конекъ Горбунокъ` and `Конекъгорбунокъ`,
    `Донъ-Кихотъ` as `Донъ Кихотъ` and `ДонъКихотъ`. Consulted only after the
    exact key fails, and recorded as its own link_method so it stays auditable.
    """
    return SQUASH.sub("", key_of(s))


STEM_CHARS = 4


def stem_key(s: str) -> str:
    """Each word truncated to its first few letters, order preserved.

    Russian adjective+noun titles decline in BOTH words, which per-word form
    generation cannot reach: `Лебединое озеро` is printed `Лебединаго озера` and
    `Лебединомъ озерѣ`, `Тщетная предосторожность` as `Тщетной
    предосторожности`, `Евгеній Онѣгинъ` as `Евгенія Онѣгина`. Truncating each
    word collapses all of those onto one key. Four characters, not five: at five
    both `озера` and `озеро` survive intact and the inflection is never trimmed.
    Used only after the exact and squashed keys fail, requires at least two
    words so the key still carries ~8 characters of signal, and is reported as
    its own link_method.
    """
    parts = [w[:STEM_CHARS] for w in SQUASH.sub(" ", key_of(s)).split() if w]
    # Only multi-word titles. A single truncated word is far too lossy to match
    # on -- it linked «Хорошо» to `Хорошенькая` -- and single-word declension is
    # already covered by generating that word's forms.
    return " ".join(parts) if len(parts) >= 2 else ""


def title_forms(title: str) -> set[str]:
    """A work title, folded, plus its form without a leading genre abbreviation."""
    t = key_of(title).strip(" .,;:!?«»„“\"'")
    out = {t}
    # "бал. Щелкунчикъ", "2-я карт. бал. Конекъ-Горбунокъ" -> the title itself
    m = re.search(r"(?:бал|оп|ком|др|феер)\.\s*(.+)$", t)
    if m:
        out.add(m.group(1).strip())
    m = re.search(r"^\d+-[ея]\s+(?:карт|д|действ|акт)\w*\.?\s*(.*)$", t)
    if m and m.group(1):
        out.add(m.group(1).strip())
    # titles decline as readily as names -- «Пахиты», «Жизели», «Конька-горбунка»
    declined = set()
    for f in list(out):
        head, _, tail = f.rpartition(" ")
        if len(tail) >= 4:
            for d in surname_forms(tail, both_genders=False):
                declined.add((head + " " + d).strip() if head else d)
    return {f for f in out | declined if len(f) >= 3}


def title_forms_extra(title: str) -> set[str]:
    """Declined forms title_forms() leaves out, for titles IN GUILLEMETS only
    (2026-10-23): the instrumental of a feminine title («съ Раймондой»,
    «Эсмеральдою») and every-word declension of a two- or three-word title
    («Царя Кандавла», «Оживленнаго сада»). Kept out of the bare-text index on
    purpose: unquoted, «Эсмеральдой» is as often the PART as the ballet."""
    base = title_forms(title)
    extra = set()
    for f in base:
        head, _, tail = f.rpartition(" ")
        if len(tail) >= 4 and tail.endswith("а"):
            extra.update((head + " " + tail[:-1] + e).strip() for e in ("ой", "ою"))
    t = key_of(title).strip(" .,;:!?«»„“\"'")
    words = t.split(" ")
    if 2 <= len(words) <= 3 and all(len(w) >= 3 for w in words):
        per = [sorted(surname_forms(w, both_genders=False) | {w}) for w in words]
        if all(len(x) <= 12 for x in per):
            extra.update(" ".join(c) for c in itertools.product(*per))
    return {f for f in extra - base if len(f) >= 3}


ALT_TITLE = re.compile(r",?\s+или\s+", re.I)


def alt_title_parts(title: str) -> list[str]:
    """The halves of an alternative title, «Катарина или Дочь разбойника» ->
    [«Катарина», «Дочь разбойника»]. A work is the umbrella over its printed
    titles (RG, 2026-10-23); the reviews and the Repertoire print either half
    or both."""
    parts = [x.strip(" .,;:«»„“\"'") for x in ALT_TITLE.split(title)]
    return [x for x in parts if len(x) >= 3] if len(parts) > 1 else []


# ------------------------------------------------------------------ scanning

HONORIFIC = re.compile(
    r"(?<![А-Яа-яЀ-ЏёЁ])"
    r"(г-жи|г-жа|г-жъ|г-жею|г-же|гг\.|г-да|г-нъ|г\.|"
    r"восп-ца|восп-цы|восп-къ|уч-ца|уч-цы|уч-къ|в-ца|в-цы|в-къ|"
    r"арт\.|балерин\w*|танцовщиц\w*)\s*",
    re.I)
INITIALS = re.compile(r"(?:[А-ЯЀ-ЏІѲѴ]\.\s*){1,3}$")
TOKEN = re.compile(r"[А-Яа-яЀ-ЏЪѢІѲѴъѣіѳѵA-Za-zÀ-ÿ][\wА-Яа-яЀ-ЏЪѢІѲѴъѣіѳѵÀ-ÿ'’-]*")
SENT_END = re.compile(r"[.!?;:]\s*$")
QUOTED = re.compile(r"[«„\"]([^»“\"]{2,120})[»“\"]")
# Role—Performer, the cast-list grammar: em dash, en dash or hyphen-with-spaces
ROLE_PERF = re.compile(r"([А-ЯЀ-ЏІѲѴ][^—–\n;]{1,60}?)\s*[—–]\s*"
                       r"((?:г-жа|г-жи|г\.|гг\.|в-къ|восп-ца|уч-ца)?\s*"
                       r"[А-ЯЀ-ЏІѲѴ][\wА-Яа-яЀ-Џъѣіѳѵ'’-]+(?:\s+\d+-[яй])?)")
# a list keeps going across these
LIST_GLUE = re.compile(r"^\s*(,|и|и\s|;|\s)+$")



def foreign_block_ids(reviews_dir: Path) -> set[str]:
    """block_ids that belong to the review on the other side of a shared page."""
    with open(reviews_dir / "review_page.csv", encoding="utf-8") as f:
        pages = {r["page_id"]: r for r in csv.DictReader(f)}
    by_page: dict[str, list[dict]] = collections.defaultdict(list)
    with open(reviews_dir / "review_block.csv", encoding="utf-8") as f:
        for b in csv.DictReader(f):
            by_page[b["page_id"]].append(b)
    for pid in by_page:
        by_page[pid].sort(key=lambda b: int(b["block_index"]))

    def pno(p: str) -> int:
        m = re.search(r"_p(\d+)$", p)
        return int(m.group(1)) if m else 0

    reviews: dict[tuple, list[str]] = collections.defaultdict(list)
    for pid, p in pages.items():
        reviews[(p["season"], p["city"], p["genre"])].append(pid)
    out: set[str] = set()
    for (_s, _c, genre), pids in reviews.items():
        pids = sorted(pids, key=pno)
        for i, pid in enumerate(pids):
            for bi in foreign_block_indices(
                    by_page[pid], is_first_page=(i == 0),
                    is_last_page=(i == len(pids) - 1), genre=genre):
                out.add(by_page[pid][bi]["block_id"])
    return out


class Lexicon:
    """Folded form -> the entity ids that claim it."""

    def __init__(self) -> None:
        self.person: dict[str, list[str]] = collections.defaultdict(list)
        self.work: dict[str, list[str]] = collections.defaultdict(list)
        # forms consulted only for a title in guillemets (title_forms_extra,
        # «или» halves): never matched in bare text
        self.work_quoted: dict[str, list[str]] = collections.defaultdict(list)
        self.role: dict[str, list[str]] = collections.defaultdict(list)
        self.theater: dict[str, list[str]] = collections.defaultdict(list)
        self.work_squashed: dict[str, list[str]] = collections.defaultdict(list)
        self.work_stemmed: dict[str, list[str]] = collections.defaultdict(list)
        self.person_meta: dict[str, dict] = {}
        self.work_meta: dict[str, dict] = {}

    def add(self, index: dict, forms: set[str], eid) -> None:
        eid = str(eid)          # duckdb hands back UUID objects
        for f in forms:
            if eid not in index[f]:
                index[f].append(eid)


def build_lexicon(db: Path, con=None) -> Lexicon:
    """`con`: an open connection to reuse (build_review_assertions.py holds the
    database read-write, and DuckDB refuses a second read-only one to it)."""
    import duckdb
    if con is None:
        con = duckdb.connect(str(db), read_only=True)
    lex = Lexicon()

    # Which roster sections a person is attested in. A ballet review names
    # dancers, but also designers, composers and administrators, so this is
    # a tie-breaker rather than a filter -- see rank_candidates.
    sections: dict[str, set[str]] = collections.defaultdict(set)
    for pid, et in con.execute("""
        select person_id, entity_type from research.person_appearance
        where entity_type is not null group by 1, 2""").fetchall():
        sections[str(pid)].add(et)

    # EVERY ordinal a person was printed under, not just the canonical one.
    # An ordinal is relative to who else is in the company that season (RG,
    # 2026-10-12), so one person legitimately carries several across the
    # years: Сергѣй Ивановичъ Пономаревъ is `2-й` while Иванъ Ивановичъ is
    # there and `1-й` after he leaves. Once entity resolution merges those
    # records -- which it now does, on a shared printed start date -- the
    # survivor has a single `ordinal_suffix`, and matching a review's
    # `Пономаревъ 2-й` against that scalar failed for all the years he was
    # printed the other way. Collected from the raw entries, through the
    # supersede chain, so a merge ADDS ordinals rather than losing them.
    # Keyed by SEASON, because that is what the ordinal is relative to. A
    # set of "every ordinal he ever had" is strictly worse than the scalar
    # it replaced -- it matches more candidates and discriminates less.
    # `Пономаревъ 2-й` in a 1908-09 review should match the man who was 2-й
    # IN 1908-09, and not the one who was 2-й a decade earlier.
    # Within one season it is still a SET: two lists can print the same man
    # differently in the same year. Сергѣй Густавовичъ Легатъ is `Легатъ 3-й`
    # in BalletArtists 1898-99..1903-04 but `Легатъ 2-й` in TheaterSchoolStaff,
    # and the reviews use both (known_issues.md #159, RG 2026-10-23). A
    # scalar let whichever list came last overwrite the other.
    ord_by_season: dict[tuple[str, str], set[str]] = collections.defaultdict(set)
    ordinals: dict[str, set[str]] = collections.defaultdict(set)
    # Which city's lists a person stands in, by season. The company lists are
    # printed per city, and a review is of one city's season: `г-жа Павлова`
    # in a Petersburg review is Анна Матвѣевна, not Moscow's Евгенія Ивановна.
    # Nothing else in the ranking knew that -- season, gender and ordinal are
    # all identical for the two -- and until 2026-10-12 the Petersburg
    # mentions resolved to the Moscow dancer on an accident of extraction.
    # Every list is printed per city (RG, 2026-11-28: the school, graduate,
    # production and administration lists too, "in the sense that they are
    # listed by city"). Only BalletArtists and Musicians pages carry the city in
    # raw.source_pages; research.person_appearance derives it for the other
    # four from the institution or heading (RG ruling 2026-11-03), so it is read
    # from there, with 'both' (Directorate staff above the split) counting for
    # either city. Until 2026-11-28 the raw page city alone was used, so a
    # pupil or a designer had no city at all. Raw is the fallback for a DB whose
    # research layer is not built yet.
    city_by_season: dict[tuple[str, str], set[str]] = collections.defaultdict(set)
    cities: dict[str, set[str]] = collections.defaultdict(set)
    try:
        city_rows = con.execute("""
            select person_id, season, city from research.person_appearance
            where city is not null""").fetchall()
    except duckdb.Error:
        city_rows = con.execute("""
            select pl.person_id, sp.season, sp.city
            from raw.person_entry pe
            join entities.person_link pl on pl.entry_id = pe.entry_id
            join raw.source_pages sp on sp.page_id = pe.page_id
            where sp.city is not null""").fetchall()
    for pid, season, city in city_rows:
        for cc in (("SP", "Moscow") if city == "both" else (city,)):
            cities[str(pid)].add(cc)
            city_by_season[(str(pid), season)].add(cc)
    for pid, fam, season in con.execute("""
        select pl.person_id, pe.family_name, sp.season
        from raw.person_entry pe
        join entities.person_link pl on pl.entry_id = pe.entry_id
        join raw.source_pages sp on sp.page_id = pe.page_id
        where pe.family_name is not null""").fetchall():
        m = re.search(r"(\d+)\s*-\s*[ейя]", str(fam))
        if m:
            ordinals[str(pid)].add(m.group(1))
            ord_by_season[(str(pid), season)].add(m.group(1))
    # Who stands in the BalletArtists list in each season: an adult member of
    # the company. A pupil honorific (`в-ца`, `восп-къ`, `уч-ца`) can never be
    # one of them -- `в-къ Стуколкинъ` as Фрицъ is not Тимофей Алексѣевичъ
    # (known_issues.md #159). Pupils mostly have no record of their own.
    lex.company_by_season = {(str(pid), season) for pid, season in con.execute("""
        select distinct pl.person_id, sp.season
        from raw.person_entry pe
        join entities.person_link pl on pl.entry_id = pe.entry_id
        join raw.source_pages sp on sp.page_id = pe.page_id
        where pe.entity_type = 'BalletArtists'""").fetchall()}
    lex.graduate_by_season = {(str(pid), season) for pid, season in con.execute("""
        select distinct pl.person_id, sp.season
        from raw.person_entry pe
        join entities.person_link pl on pl.entry_id = pe.entry_id
        join raw.source_pages sp on sp.page_id = pe.page_id
        where pe.entity_type = 'Graduates'""").fetchall()}
    lex.company_seasons = collections.defaultdict(set)
    for pid, s2 in lex.company_by_season:
        lex.company_seasons[pid].add(s2)
    lex.ordinal_by_season = dict(ord_by_season)
    lex.city_by_season = city_by_season
    lex.cities = cities

    for pid, fam, disp, ordn, first, last in con.execute("""
        select person_id, canonical_family_name, display_name, ordinal_suffix,
               first_attested_season, last_attested_season
        from research.person where canonical_family_name is not null""").fetchall():
        own = set(ordinals.get(str(pid), set()))
        if ordn:
            m = re.search(r"\d+", ordn)
            if m:
                own.add(m.group(0))
        lex.person_meta[str(pid)] = {"family": fam, "display": disp, "ordinal": ordn,
                                "gender": person_gender(disp, fam),
                                "ordinals": own,
                                "first_season": first, "last_season": last,
                                "sections": sections.get(str(pid), set())}
        lex.add(lex.person, surname_forms(fam), pid)

    # Who the ballet production lists credit with MUSIC. A bare `Пуни` after
    # `музыка` is the composer, but on season, gender and the ballet-roster
    # tie-break the dancer Леонтина-Констанція Пуни won every such mention in
    # 1903-05 (RG, 2026-10-21: teach the matcher the role around the name).
    # See music_cue_before and rank_candidates.
    for (pid,) in con.execute("""
        select distinct person_id from research.production_credit
        where role_category in ('music', 'instrumentation')
          and person_id is not null""").fetchall():
        if str(pid) in lex.person_meta:
            lex.person_meta[str(pid)]["composer"] = True

    # Every spelling the ROSTERS recorded for a person, not only the canonical
    # one. Entity resolution merges variants correctly -- `Балашева` and
    # `Балашова` are both Александра Балашова, printed both ways across the
    # years -- but research.person keeps one canonical form, so a review
    # printing the variant found nobody. Worse, the form generator then matched
    # `Балашева` to the MALE `Балашевъ` through its cross-gender forms, which is
    # exactly what the gender-contradiction check was catching: 20 of those 76
    # flags were this one ballerina. 949 spellings across 594 people were
    # invisible this way.
    #
    # An ordinal inside a variant (`Іогансонъ 1-й`) is stripped first, because
    # the ranker scores ordinals separately.
    n_variant = 0
    for pid, variant in con.execute("""
        select pl.person_id, pe.family_name
        from raw.person_entry pe
        join entities.person_link pl on pl.entry_id = pe.entry_id
        join research.person p on p.person_id = pl.person_id
        where pe.family_name is not null and pe.family_name <> ''
          and pe.family_name <> p.canonical_family_name
        group by 1, 2""").fetchall():
        bare = re.sub(r"\s*\d+-[яйе][яй]?\s*$", "", (variant or "").strip(" .,")).strip()
        if len(bare) < 3 or str(pid) not in lex.person_meta:
            continue
        lex.add(lex.person, surname_forms(bare), pid)
        n_variant += 1
    lex.n_variant_spellings = n_variant

    # Scan-verified spellings the ROSTERS never used, from
    # docs/eval/review_person_variants.csv. The rosters' own variants are
    # indexed above; this covers the other direction -- a review printing a
    # form no roster carries. Keyed on the canonical SURNAME, not a person_id,
    # because the review often gives no ordinal: `Соляниковъ` maps to
    # `Солянниковъ`, where the rosters hold two men, and the ranker chooses.
    #
    # Deliberately curated rather than inferred. Spreading variants across a
    # family automatically was tried and reverted: it fixed two cases and cost
    # 70 resolutions elsewhere, because it admits every family member as a
    # candidate for every mention.
    variants_path = Path("docs/eval/review_person_variants.csv")
    n_curated = 0
    if variants_path.exists():
        by_canon = collections.defaultdict(list)
        for q, meta in lex.person_meta.items():
            by_canon[(meta["family"] or "").strip()].append(q)
        with open(variants_path, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                printed = (row.get("printed_in_review") or "").strip()
                canon = (row.get("roster_canonical_family_name") or "").strip()
                if not printed or not canon:
                    continue
                for q in by_canon.get(canon, []):
                    lex.add(lex.person, surname_forms(printed), q)
                    n_curated += 1
    lex.n_curated_variants = n_curated



    quoted_titles: list[tuple] = []
    for wid, title, genre, parent, is_excerpt in con.execute("""
        select work_id, canonical_title, canonical_genre,
               -- research.work.parent_genre was dropped on 2026-10-13; a work is ballet
               -- here when any of its performances is of the ballet company
               case when exists (select 1 from research.performance p
                                 where p.work_id = w.work_id and p.discipline = 'ballet') then 'ballet' end,
               excerpt_of_work_id is not null
        from research.work w where canonical_title is not null
          -- review-only works link by explicit override rows, never by title
          and coalesce(w.work_source, 'repertoire') <> 'review'""").fetchall():
        lex.work_meta[str(wid)] = {
            "title": title, "genre": genre, "parent": parent,
            # the stored flag OR the title's own shape
            "is_excerpt": bool(is_excerpt) or excerpt_shaped(title),
        }
        # An excerpt row is indexed under its LITERAL title only. Its
        # genre/act-stripped reduction is by construction the parent's title --
        # `2-е д. бал. Коппелія` reduces to `коппелія` -- so generating that
        # form made every bare title ambiguous against its own excerpts:
        # «Коппелія» came back with 5 candidates, 4 of them its own act records.
        forms = ({key_of(title).strip(" .,;:!?«»„“\"'")}
                 if lex.work_meta[str(wid)]["is_excerpt"] and excerpt_shaped(title)
                 else title_forms(title))
        if not lex.work_meta[str(wid)]["is_excerpt"] or not excerpt_shaped(title):
            quoted_titles.append((wid, title))
        lex.add(lex.work, forms, wid)
        for f in forms:
            sq = squash(f)
            if sq and str(wid) not in lex.work_squashed[sq]:
                lex.work_squashed[sq].append(str(wid))
            st = stem_key(f)
            if st and str(wid) not in lex.work_stemmed[st]:
                lex.work_stemmed[st].append(str(wid))

    # Every title the Repertoire PRINTED for a work, not only the canonical one.
    # A work is the umbrella over its printed variants (RG, 2026-10-23): once
    # «Жизель или Виллисы» or «Граціела» is folded into Жизель / Граціелла,
    # research.work no longer carries that spelling, and a review printing it
    # found nothing. The same reasoning as the person-variant index above.
    # Excerpt-shaped printings are left out (they are their own rows).
    # Snapshot of the CANONICAL-title index: a printed spelling is barred only
    # when it is another work's canonical title. Checked against the live index
    # it was first-come-first-served (the query is unordered), so «Донъ Кихотъ»,
    # printed for the ballet and the comedy alike, went to either one.
    canon_index = {k: list(v) for k, v in lex.work.items()}
    for wid, printed in con.execute("""
        select distinct p.work_id, p.verbatim_title
        from research.performance p join research.work w on w.work_id = p.work_id
        where w.excerpt_of_work_id is null and p.verbatim_title is not null
          and p.verbatim_title <> w.canonical_title
        order by 1, 2""").fetchall():
        if str(wid) not in lex.work_meta or excerpt_shaped(printed):
            continue
        # a printed title that IS another work's canonical title is that work's
        # name, not a variant of this one: the 17 Jan 1896 Большой performance,
        # printed «Эсмеральда», counts as «Катарина» (RG, 2026-11-04), and must
        # not make a review's «Эсмеральдой» ambiguous between the two
        own = key_of(printed).strip(" .,;:!?«»„“\"'")
        if any(w != str(wid) for w in canon_index.get(own, ())):
            continue
        # never a spelling that already names ANOTHER work: «Карменъ» printed
        # for one Жизель (RG's 16 Sep 1907 ruling) must not pull «Кармена»
        # away from Bizet's opera
        quoted_titles.append((wid, printed))
        forms = {f for f in title_forms(printed)
                 if not any(w != str(wid) for w in canon_index.get(f, ()))}
        lex.add(lex.work, forms, wid)
        for f in forms:
            sq = squash(f)
            if sq and str(wid) not in lex.work_squashed[sq]:
                lex.work_squashed[sq].append(str(wid))
            st = stem_key(f)
            if st and str(wid) not in lex.work_stemmed[st]:
                lex.work_stemmed[st].append(str(wid))

    # The quoted-only index: extra declined forms of every title, and each half
    # of an «или» title («Царь-дѣвица» -> Конекъ-горбунокъ, RG 2026-10-23).
    # Never a form that already names another work.
    for wid, t in sorted(quoted_titles, key=lambda x: (str(x[0]), x[1])):
        cands = title_forms_extra(t)
        for half in alt_title_parts(t):
            cands |= title_forms(half) | title_forms_extra(half)
        for f in cands:
            if any(w != str(wid) for w in canon_index.get(f, ())):
                continue
            if str(wid) not in lex.work_quoted[f]:
                lex.work_quoted[f].append(str(wid))

    for (role,) in con.execute("""
        select distinct role_name from raw.person_entry_credit
        where role_name is not null and role_name <> ''""").fetchall():
        base = key_of(role).strip(" .,;:")
        if len(base) < 3:
            continue
        # roles appear in oblique cases as often as not -- `въ роли Мирты`,
        # `Зюльме`, `Матильды` all surfaced as unknowns before this
        forms = {base}
        head, _, tail = base.rpartition(" ")
        target = tail if head else base
        for f in surname_forms(target):
            forms.add((head + " " + f).strip() if head else f)
        for f in forms:
            if len(f) >= 3 and str(role) not in lex.role[f]:
                lex.role[f].append(str(role))

    for tid, name in con.execute(
            "select theater_id, canonical_name from research.theater").fetchall():
        lex.add(lex.theater, surname_forms(name), tid)
    # Большой, Малый and Новый are also plain adjectives («Большой маршъ», «Новыя декораціи»): those theaters count
    # only when «театръ» follows (theater_ok). RG 2026-11-04, research-layer review: "Yes, fix them".
    lex.adjective_theaters = {str(tid) for tid, name in con.execute(
        "select theater_id, canonical_name from research.theater").fetchall() if name in ("Большой", "Малый", "Новый")}
    # institution vocabulary: adjectival, inflected, and absent from research.theater. The Маріинскій, Александринскій
    # and Михайловскій are in research.theater above; an INST: tag for them as well made every such mention ambiguous
    # (two candidates), so none linked (2026-11-04).
    for name, tid in [("Императорскій", "INST:imperial"),
                      ("Эрмитажный", "INST:hermitage"),
                      ("Красносельскій", "INST:krasnoe_selo"),
                      ("Московскій", "INST:moscow"),
                      ("Петербургскій", "INST:petersburg")]:
        lex.add(lex.theater, surname_forms(name), tid)
    return lex


THEATRE_NEXT = re.compile(r"[\s\-\u00ad]*т[\s\-\u00ad]*е[\s\-\u00ad]*а[\s\-\u00ad]*т[\s\-\u00ad]*р", re.I)


def theater_ok(lex, ids, text: str, end: int) -> bool:
    """A theater mention stands unless its only candidates are adjective-named theaters (Большой, Малый, Новый) and
    «театръ» (hyphenated across a line or not) does not follow the word."""
    adj = getattr(lex, "adjective_theaters", set())
    if not ids or not all(str(i) in adj for i in ids):
        return True
    return bool(THEATRE_NEXT.match(text[end:end + 16]))


# ------------------------------------------------------------------- ranking

FEM_HON = {"г-жа", "г-жи", "г-жъ", "г-жею", "г-же", "восп-ца", "восп-цы",
           "уч-ца", "уч-цы", "в-ца", "в-цы", "балерина", "танцовщица"}
# «г-да» (господа) is NOT masculine: all five in the reviews (1902-03 Moscow «Эсмеральда» captions)
# head mixed lists («Г-да Гельцеръ, Ѳедорова 2, Домашевъ»), so a «г-да» list takes each name's
# gender from its form. It stays a list honorific (LIST_HONORIFICS). Captions audit 2026-11-30.
MASC_HON = {"г.", "гг.", "г-нъ", "в-къ", "уч-къ", "восп-къ"}
PUPIL_HON = {"восп-ца", "восп-цы", "восп-къ", "уч-ца", "уч-цы", "уч-къ",
             "в-ца", "в-цы", "в-къ", "восп."}
FEM_CANON = ("ова", "ева", "ина", "ына", "ская", "цкая", "ая", "а")
MASC_CANON = ("овъ", "евъ", "инъ", "ынъ", "скій", "цкій", "ъ")
FEM_SURFACE = ("ая", "ой", "ую", "ою", "ой", "ы")
MASC_SURFACE = ("ій", "ый", "имъ", "аго", "ого", "ому", "омъ", "ъ", "ымъ")
SURFACE_ORDINAL = re.compile(r"(\d+)-([яй])")


# A pupil word that introduces a list of names, and the evidence token it stands
# for (gender + pupil status, read by surface_gender and the pupil guard). The
# matcher's HONORIFIC pattern knows only the abbreviations «в-ца», «восп-цы»; the
# reviews also spell the word out («воспитанницы» 160x) and use the plural «в-ки»
# (ranked-link audit L090, L147: pupils linked to company members). Read here
# without making them honorifics, so spans and the review_mention_links.csv keys
# stay as they are (2026-11-29, docs/eval/link_faults_2026-11-29).
PUPIL_WORD = re.compile(
    r"(?<![А-Яа-яЀ-ЏёЁ])(воспитанниц\w*|учениц\w*|воспитанник\w*|учени(?:къ|ки|ковъ)|"
    r"в-ки|восп-ки|уч-ки|в-цы|восп-цы|уч-цы|восп\.)", re.I)
SCHOOL_PHRASE = re.compile(
    r"\s*(?:Императорскаго\s+)?(?:С\.\s*-\s*Петербургскаго\s+|Московскаго\s+)?"
    r"[Тт]еатральнаго\s+[Уу]чилища[\s:—–-]*")
LIST_ITEM_RUN = re.compile(
    r"^(?:[\s,]|и(?=\s)|[А-ЯЁЀ-ЏЪѢІѲѴA-Z]\.|[А-ЯЁЀ-ЏЪѢІѲѴA-Z][\w'’-]+|\d+(?:-[яйе][яй]?)?)*$")


LIST_HONORIFICS = {"г-жи", "г-жъ", "гг.", "г-да", "в-цы", "восп-цы", "уч-цы", "в-ки", "восп-ки", "уч-ки"}

def pupil_list_intro(text: str, a: int) -> str:
    """The evidence token for a name at `a` standing inside a list that a pupil
    word or an honorific introduces, or ''. Only list items (names, initials,
    ordinals -- bare digits included --, «,», «и») may stand between the
    introducer and the name; «;», a full stop or any other word ends the list.

    The honorific case (2026-11-29): the honorific pass in scan_block stops a
    list at a bare-digit ordinal («г-жи Ѳедорова 3, Грекова 1, …»), and names
    after it reached the bare pass with no evidence. Making that pass step over
    the digit lengthens later spans and reorders mentions, which would orphan or
    silently misapply review_mention_links.csv rows; reading the introducer
    here leaves spans and order exactly as they were."""
    window = text[max(0, a - 400):a]
    hits = [(m.end(), m.group(1), "pupil") for m in PUPIL_WORD.finditer(window)]
    hits += [(m.end(), m.group(1), "hon") for m in HONORIFIC.finditer(window)]
    if not hits:
        return ""
    end, word, kind = max(hits)
    rest = re.sub(r"^[\s:—–-]+", " ", window[end:])
    sp = SCHOOL_PHRASE.match(rest)
    if sp:
        rest = rest[sp.end():]
    if not LIST_ITEM_RUN.match(rest):
        return ""
    w = word.strip().lower()
    if kind == "hon":
        # only a PLURAL honorific governs a list: «г-жа М. Петипа, Бекефи» is a
        # pas de deux, one woman and then a man
        return w if w in LIST_HONORIFICS else ""
    if w.startswith(("воспитанниц", "учениц")) or w in ("в-цы", "восп-цы", "уч-цы"):
        return "восп-цы"
    if w == "восп.":
        return "восп."
    return "восп-къ"

def contradicts_honorific(surface: str, honorific: str) -> bool:
    """Does the printed name itself point to the other gender from the honorific?
    Only the reliable signals: a gendered surname form (-овъ/-скій vs -ова/-ская,
    canon_gender), a feminine nominative ordinal `-я`, and `-й` on a surname that is
    not feminine in form (`Легатъ 1-й` after «г-жи»; `Павловой 2-й` is the feminine
    oblique and says nothing)."""
    h = honorific.strip().lower()
    want = "f" if h in FEM_HON else ("m" if h in MASC_HON else None)
    if not want:
        return False
    fam = SURFACE_ORDINAL.sub("", surface).strip()
    g = canon_gender(fam)
    m = SURFACE_ORDINAL.search(surface)
    if not g and m:
        if m.group(2) == "я":
            g = "f"
        elif not fam.endswith(("ой", "ою", "ая", "ую")):
            g = "m"
    return bool(g and g != want)


def canon_gender(family: str) -> str | None:
    """Gender from the surname, ONLY where Russian actually marks it.

    The Slavic possessive and adjectival families inflect (-овъ/-ова,
    -скій/-ская) and are reliable. Nothing else is, and guessing from a final
    hard sign is actively harmful: `Ваземъ`, `Гейтенъ`, `Борхардтъ`, `Эрлеръ`,
    `Бастманъ`, `Мендесъ` are indeclinable and identical for both genders, and
    in this corpus they belong overwhelmingly to WOMEN -- Екатерина Ваземъ and
    Лидія Гейтенъ were among the period's leading ballerinas. An earlier
    version read the final `ъ` as masculine and penalised the correct candidate
    by 5 points; the smoke test surfaced 128 such mismatches, nearly all of
    them the rule's fault rather than the match's. `-а` is no safer: Петипа is
    a man.

    Returning None costs nothing -- the ranker simply scores no gender evidence
    and falls back to season and ordinal.
    """
    if family.endswith(("ская", "цкая")):
        return "f"
    if family.endswith(("скій", "цкій")):
        return "m"
    if family.endswith(("ова", "ева", "ина", "ына")):
        return "f"
    if family.endswith(("овъ", "евъ", "инъ", "ынъ")):
        return "m"
    return None


# Russian men's names that end like women's: never read these as feminine.
MALE_A_NAMES = {"илья", "никита", "ѳома", "фома", "кузьма", "лука", "савва",
                "иона", "сила", "ѳока", "фока", "ерема", "емеля", "миша", "саша",
                "коля", "ваня", "петя", "гаврила", "данила", "лукья"}


def person_gender(display: str, family: str) -> str | None:
    """Gender of a research.person record, for checking against an honorific.

    canon_gender reads only the surname, and only where Russian inflects it,
    so for `Легатъ`, `Чекетти`, `Крюгеръ`, `Гердтъ` it says nothing -- and an
    honorific could never veto the wrong sibling: `г. Легатъ 3-й` (Сергѣй)
    went to Евгенія Густавовна, `г-жа Чекетти` to Энрико (known_issues.md
    #159, 2026-10-23). The patronymic is the reliable marker (-овна/-евна/
    -ична vs -овичъ/-евичъ/-ичъ); then the record's own printed ordinal
    (`1-я` vs `1-й`); the surname last.
    """
    fam_part, _, given = (display or "").partition(",")
    words = given.split()
    if len(words) >= 2:
        pat = words[-1].rstrip(".,")
        if pat.endswith(("вна", "чна", "шна")):
            return "f"
        if pat.endswith(("вичъ", "ичъ", "вич", "ич")):
            return "m"
    m = re.search(r"\d+\s*-\s*([яй])\b", fam_part)
    if m:
        return "f" if m.group(1) == "я" else "m"
    # A first name alone (guest artists often have no patronymic: `Джури,
    # Адель`, `Мендесъ, Джульетта`, `Болъмъ, Адольфъ-Эмиль`). Without this
    # they scored no gender while every same-surname rival with a patronymic
    # did, and lost their own mentions on ties.
    if words:
        first = words[0].rstrip(".,").split("-")[0].lower()
        if len(first) > 2 and not first.endswith("."):
            if first in MALE_A_NAMES:
                return "m"
            if first.endswith(("ъ", "й")):
                return "m"
            if first.endswith(("а", "я", "ль")) or first == "любовь":
                return "f"      # Адель, Рашель; other -ь names (Игорь) say nothing
    return canon_gender(family or "")


def surface_gender(surface: str, honorific: str) -> str | None:
    """Gender of the mention, from the honorific first and the ending second.

    The honorific is the reliable half -- `г-жа` vs `г.` is unambiguous, while
    an ending is not: `Павлова` is both the feminine nominative and the
    masculine genitive of `Павловъ`.
    """
    h = honorific.strip().lower()
    # `г.` is sometimes a slip for `г-жа`, or an initial (RG, 2026-10-10: not a
    # hard rule). A feminine nominative ordinal printed on the name itself
    # (`г. Штихлингъ 2-я`) outweighs it. Only `-я`: `-й` is also the feminine
    # oblique (`Павловой 2-й`), so it proves nothing.
    if h in ("г.", "гг.") and re.search(r"\d+-я\b", surface):
        return "f"
    if h in FEM_HON:
        return "f"
    if h in MASC_HON:
        return "m"
    low = surface.strip()
    if low.endswith(("ая", "ую", "ою")):
        return "f"
    if low.endswith(("ій", "ый", "аго", "ого", "ому", "ымъ", "имъ")):
        return "m"
    return None


def season_covers(first: str | None, last: str | None, season: str) -> bool | None:
    """Whether a person was attested across this season. None when unknown."""
    if not first or not last or not season:
        return None
    return first <= season <= last


def rank_candidates(ids: list[str], surface: str, honorific: str, season: str,
                    lex: "Lexicon", initials: str = "",
                    genre: str = "", city: str = "",
                    music_cue: bool = False, ord_hint: str = "",
                    context: str = "") -> tuple[str, int, str]:
    """_rank_core, then one city check on its pick (ranked-link audit
    2026-11-28, fault 2; docs/eval/ranked_link_audit_2026-11-28/city_fix.md).

    A review is of one city's season. When the pick is NOT on that city's lists
    this season but a gender-compatible candidate IS, the pick is not safe: a
    bare Moscow «Кузнецовъ» went to Petersburg's Михаилъ Алексѣевичъ while
    Moscow's Владиміръ Николаевичъ was in the company. One such candidate
    takes the link; several leave a tie. Not applied when the pick rests on
    the print's own evidence (initials, an ordinal, a music credit), which is
    how guests and designers from the other city are named («г. С. Легатъ»,
    «художника А. Я. Головина»). A flat city score was tried first and
    undid 443 correct links by breaking the exact ties the ballet-roster
    tie-break exists to settle.
    """
    pick, margin, why = _rank_core(ids, surface, honorific, season, lex, initials,
                                   genre, city, music_cue, ord_hint)
    if not city or margin < 4 or not pick:
        return pick, margin, why
    if any(w in why.split("+") for w in ("initials", "ordinal", "music-credit")) \
            or why.startswith("ordinal is unique"):
        return pick, margin, why
    # Staying in one's own city is a pattern, not a rule (RG, 2026-11-28). The
    # text near the name can say otherwise: the OTHER city's theatres or school,
    # or a guest appearance. Then the check stands aside and the ranker's pick
    # stays. (This city's own name is no counter-evidence: «окончившіе курсъ …
    # Московскаго Театральнаго Училища» in a Moscow review confirms it.)
    other = OTHER_CITY_CUE.get(city)
    if context and ((other and other.search(context)) or GUEST_CUE.search(context)):
        return pick, margin, why
    here = lambda p: city in (getattr(lex, "city_by_season", {}).get((p, season)) or ())
    # The pick must be shown to be ELSEWHERE, not merely not shown here: the
    # school and graduate lists carry no city, so a pupil has none, and on the
    # first test run «воспитанники … Осиповъ» went to Осиповъ the orchestra
    # musician. Elsewhere = on another city's list this season, or (no list
    # this season) a city record that never includes this one.
    now = getattr(lex, "city_by_season", {}).get((pick, season)) or set()
    ever = getattr(lex, "cities", {}).get(pick) or set()
    if city in now or not (now or ever) or (not now and city in ever):
        return pick, margin, why
    want_g = surface_gender(surface, honorific) or (
        canon_gender(SURFACE_ORDINAL.sub("", surface).strip()) if ord_hint or SURFACE_ORDINAL.search(surface) else None)
    def compatible(p: str) -> bool:
        meta = lex.person_meta.get(p, {})
        g = meta.get("gender")
        if want_g and g and want_g != g:
            return False
        surf_g = canon_gender(SURFACE_ORDINAL.sub("", surface).strip())
        return not (surf_g and g and surf_g != g)
    rivals = [p for p in ids if p != pick and here(p) and compatible(p)]
    if len(rivals) > 1 and genre == "Ballet":
        # Once every list has its city, a Moscow «Никитинъ» has Moscow rivals
        # from the school and production staff too; in a ballet review the one
        # in that season's company is meant (the rule the ballet-roster
        # tie-break in _rank_core already applies).
        dancers = [p for p in rivals
                   if (p, season) in getattr(lex, "company_by_season", set())]
        if len(dancers) == 1:
            rivals = dancers
    if len(rivals) == 1:
        return rivals[0], 99, (why + "+city-switch").lstrip("+")
    if len(rivals) > 1:
        return pick, 0, f"tie(city: {len(rivals)} in {city} this season)"
    return pick, margin, why


OTHER_CITY_CUE = {"Moscow": re.compile(r"петербург|с\.\s*-\s*п", re.I),
                  "SP": re.compile(r"москв|московск", re.I)}
GUEST_CUE = re.compile(r"гастрол|приглашенн|пріѣзж|пріѣхавш|гостя|гостью|гостья", re.I)


def _rank_core(ids: list[str], surface: str, honorific: str, season: str,
               lex: "Lexicon", initials: str = "",
               genre: str = "", city: str = "",
               music_cue: bool = False, ord_hint: str = "") -> tuple[str, int, str]:
    """Best candidate, its margin, and why. NEVER gates: a zero-scoring
    candidate set still returns the full list to the caller untouched.

    The design is explicit that season must rank rather than filter -- a hard
    season+ordinal gate left 15.5% of mentions with no candidate at all, since
    guest artists, roster gaps and ordinal mismatches are all common.
    """
    want_g = surface_gender(surface, honorific)
    # Compare the NUMBER only. `Павловой 2-й` is the oblique of the feminine
    # `Павлова 2-я`, so the literal suffix `2-й` looks masculine and an exact
    # string match penalised Anna Pavlova on her own mentions. Gender is scored
    # separately and separates `Легатъ 1-й` from `Легатъ 1-я` on its own.
    m = SURFACE_ORDINAL.search(surface)
    # ord_hint: an ordinal printed just after the mention's span (a bare `3`,
    # or `2-я` after a bare-pass name, whose span stops at the surname). The
    # span itself is left alone so that review_mention_links.csv, keyed by
    # surface, still finds every row.
    want_ord = m.group(1) if m else (ord_hint or None)
    # A name followed by an ordinal is a nominative list entry (`Иванова 5,`,
    # `Соколова 2-я,`), so the surname's own gender can be trusted there even
    # though `-ова` is otherwise also the masculine genitive (see
    # surface_gender). Without this, the hint sent `Иванова 5` (Moscow) to
    # Ивановъ 1-й, Иванъ, once printed `Ивановъ 5-й` in SP (2026-11-28 diff).
    # Only when the hint supplied the ordinal; every other path is unchanged.
    if want_g is None and not m and ord_hint:
        want_g = canon_gender(surface.strip())

    # An ordinal is the roster's OWN disambiguator -- it exists precisely to
    # separate same-surname people -- so when the print gives one and exactly
    # one candidate carries it, that settles it. Scoring could not: Anna
    # Pavlova is attested in research.person for 1907-08 only, because that is
    # where the rosters place her, so on her mentions in every other season a
    # longer-serving Павлова drew level on the season bonus. 79 of her own
    # mentions were unresolved for that reason.
    def ordinals_for(pid: str) -> set[str]:
        """The ordinals this person carried in THIS season, else all of them."""
        o = getattr(lex, "ordinal_by_season", {}).get((pid, season))
        return set(o) if o else (lex.person_meta.get(pid, {}).get("ordinals") or set())

    def cities_for(pid: str) -> set[str]:
        """The city lists this person stood in THIS season, else in any."""
        c = getattr(lex, "city_by_season", {}).get((pid, season))
        return c or getattr(lex, "cities", {}).get(pid) or set()

    def only_one_here(pids: list[str]) -> str | None:
        """The one candidate in the review's city -- when every candidate has
        a city at all. A person known only from the school or production
        lists has none, and absence of a city is not evidence of another."""
        if not city or len(pids) < 2 or not all(cities_for(p) for p in pids):
            return None
        here = [p for p in pids if city in cities_for(p)]
        if len(here) != 1:
            return None
        meta = lex.person_meta.get(here[0], {})
        # Two guards, both from wrong picks seen when this was first tried.
        # In a ballet review the city may choose between dancers, not hand a
        # bare `Степановъ` to the one Степановъ in that city's orchestra.
        if genre == "Ballet" and "BalletArtists" not in (meta.get("sections") or ()):
            return None
        # And never across gender: `Никитина` is not Никитинъ, Алексѣй
        # Никитичъ. Same looser ending test as the ballet-roster tie-break.
        surf_g = canon_gender(SURFACE_ORDINAL.sub("", surface).strip())
        g = meta.get("gender")
        if surf_g and g and surf_g != g:
            return None
        return here[0]

    if want_ord:
        exact = [pid for pid in ids if want_ord in ordinals_for(pid)]
        # Each city numbers its own homonyms, so `Павлова 1-я` is one woman in
        # Petersburg and another in Moscow.
        via_city = ""
        if len(exact) > 1:
            here = only_one_here(exact)
            if here:
                exact, via_city = [here], " in this city"
        if len(exact) == 1:
            g = lex.person_meta.get(exact[0], {}).get("gender")
            if not (want_g and g and want_g != g):
                return exact[0], 99, "ordinal is unique among candidates" + via_city

    scored = []
    for pid in ids:
        meta = lex.person_meta.get(pid)
        if not meta:
            scored.append((0, pid, ""))
            continue
        score, why = 0, []
        meta_ords = ordinals_for(pid)
        meta_ord = sorted(meta_ords)[0] if meta_ords else None
        if want_ord and meta_ords:
            if want_ord in meta_ords:
                score += 6
                why.append("ordinal")
            else:
                score -= 4
        elif want_ord and not meta_ord:
            score -= 1
            why.append("ordinal-absent")
        elif not want_ord and meta_ord:
            score -= 2            # the print gives an ordinal when one is needed
        g = meta.get("gender")
        if want_g and g:
            if want_g == g:
                score += 4
                why.append("gender")
            else:
                score -= 5
        # The print's own disambiguator, like the ordinal: when it names
        # initials, they are there to tell same-surname people apart.
        if initials:
            # Ѳ and Ф spell the same sound and the lists use both: the roster
            # has Арендсъ, Андрей Федоровичъ, the review prints `А. Ѳ. Арендсъ`.
            initials = initials.replace("Ѳ", "Ф")
            mine = initials_of(meta.get("display") or "").replace("Ѳ", "Ф")
            if mine:
                if mine.startswith(initials) or initials.startswith(mine):
                    score += 7
                    why.append("initials")
                else:
                    score -= 4
        # The print's role: after `музыка`, the person credited with music in
        # the production lists. Worth more than season (+5) so that a dancer
        # on this season's roster cannot outrank the composer; initials still
        # speak (+7 / -4), so `музыка Ц. Пуни` stays with Cesare and not his
        # son Николай Цезаревичъ.
        if music_cue and meta.get("composer"):
            score += 8
            why.append("music-credit")
        cov = season_covers(meta.get("first_season"), meta.get("last_season"), season)
        if cov is True:
            score += 5
            why.append("season")
        elif cov is False:
            score -= 2            # ranked down, not excluded
        scored.append((score, pid, "+".join(why)))

    scored.sort(key=lambda x: -x[0])
    best = scored[0]
    margin = best[0] - (scored[1][0] if len(scored) > 1 else -99)

    # Everything else being equal, a ballet review means the dancer. Before
    # this, `Пономаревъ` in a cast list tied at margin 0 on all 38 of its
    # mentions, between Иванъ Ивановичъ of the ballet company and Евгеній
    # Петровичъ of the Administration -- both cover the season, so season,
    # gender and ordinal all score identically and nothing else spoke.
    #
    # Applied ONLY to a dead tie at the top, and only when exactly one tied
    # candidate is on the ballet roster. As a score bonus this would have
    # had to be worth 4 to clear the resolution threshold, and at 4 it would
    # start cancelling the initials signal (+7) that correctly picks the
    # composer in `музыка А. К. Глазунова`. A tie-break cannot disturb any
    # mention that already resolves.
    if genre == "Ballet" and margin == 0:
        tied = [pid for sc, pid, _ in scored if sc == best[0]]
        # `surface_gender` deliberately ignores an `-ова` ending, because it
        # is also the masculine genitive -- so on a bare surname gender does
        # not score at all, and without this guard the tie-break ran
        # unopposed and sent `Панова`, inside a `г-жи` list, to Пановъ,
        # Николай Викторовичъ. The looser ending test is still worth
        # consulting HERE: it cannot resolve a mention on its own, but it
        # can veto a candidate of the wrong gender.
        surf_g = canon_gender(SURFACE_ORDINAL.sub("", surface).strip())
        dancers = [
            pid for pid in tied
            if "BalletArtists" in (lex.person_meta.get(pid, {}).get("sections") or ())
            and not (surf_g and (g2 := lex.person_meta.get(pid, {}).get("gender"))
                     and surf_g != g2)
        ]
        if len(dancers) == 1:
            why = (best[2] + "+ballet-roster").lstrip("+")
            return dancers[0], 99, why
    # Last, and for the same reason a tie-break and not a score: among
    # candidates nothing else separates, the one in the review's own city.
    # Not when the print gives initials that none of the tied candidates has
    # («Е. А. и А. А. Бѣловы», 1912-13): city would then choose between people
    # the print has already ruled out (2026-11-28, city_fix.md).
    tied_ini = [initials_of(lex.person_meta.get(pid, {}).get("display") or "").replace("Ѳ", "Ф")
                for sc, pid, _ in scored if sc == best[0]]
    ini = initials.replace("Ѳ", "Ф") if initials else ""
    # a capitalised honorific reads as an initial («Г. Тихомировъ», «Г. Н.
    # Легата»), so a leading Г is also tried without it
    forms = [f for f in {ini, ini[1:] if ini.startswith("Г") else ini} if f]
    ini_ruled_out = bool(forms) and not any(
        m and (m.startswith(f) or f.startswith(m)) for m in tied_ini for f in forms)
    if ini.startswith("Г") and len(ini) == 1:
        ini_ruled_out = False
    if margin == 0 and not ini_ruled_out:
        here = only_one_here([pid for sc, pid, _ in scored if sc == best[0]])
        if here:
            return here, 99, (best[2] + "+city").lstrip("+")
    return best[1], margin, best[2]


# ------------------------------------------------------------------- matching

HONORIFIC_GLUE = re.compile(r"\s*(?:,|и|;)\s*")
ORDINAL = re.compile(r"\s*(\d+-[яйе][яй]?)")
# A BARE-digit ordinal after a name: `г-жи Ѳедорова 3, Грекова 1, …`, `Симонова 2`,
# the form several seasons print instead of `3-я`. Ranked-link audit 2026-11-28
# (docs/eval/ranked_link_audit_2026-11-28/): ORDINAL above never matched it, so (a)
# the ordinal never reached rank_candidates -- `Иванова 3` in a Moscow review went to
# an SP Иванова -- and (b) inside an honorific list the digit broke the comma glue
# and ended the list, sending every later name to the bare pass. One digit only,
# and only before list punctuation or `и`, so `25 января` or `5 разъ` never match.
BARE_ORD = re.compile(r"\s+([1-9])(?!\d)(?=\s*(?:[,;.)—–:]|и\s|$))")


def ordinal_after(text: str, b: int) -> str:
    """The ordinal NUMBER printed right after position b, either form, or ''."""
    m = ORDINAL.match(text, b)
    if m:
        return re.match(r"\d+", m.group(1)).group()
    m = BARE_ORD.match(text, b)
    return m.group(1) if m else ""
# tokens that are grammatically capitalised but never a mention
STOP_CAPS = {"императорскихъ", "императорских", "его", "ея", "величества",
             "петербургъ", "петербург", "москва", "москвѣ", "москве",
             "россии", "россія", "росси", "театръ", "театр", "балет",
             "балетъ", "опера", "драма", "сезонъ", "сезон"}


def is_ballet_work(meta: dict) -> bool:
    if (meta.get("parent") or "") == "ballet":
        return True
    g = (meta.get("genre") or "").lower()
    return g.startswith(("бал", "ballet"))


def is_sentence_initial(text: str, start: int) -> bool:
    before = text[:start].rstrip()
    return not before or bool(SENT_END.search(before + " "))


# --------------------------------------------------------------- initials
# A surname in -ова/-ева/-ина/-ына is a feminine NOMINATIVE or a masculine
# GENITIVE: the genitive ending is -а, and on a stem in -овъ that spells
# exactly the feminine form. The corpus is full of the second -- "музыка
# А. К. Глазунова", "декорація академика М. И. Бочарова", "по рисункамъ
# художника Е. П. Пономарева".
#
# A first attempt generated the masculine nominative and looked it up. That
# was the wrong diagnosis and the code never fired once: `surname_forms`
# already produces the feminine form from every roster `-овъ`, so the key
# was in the lexicon all along. The mentions were not unmatched -- they were
# AMBIGUOUS, tied across 2, 7 and 9 men of the same surname.
#
# What actually separates them is the thing the print puts right in front:
# the initials. `Пономаревъ` has nine candidates and `Е. П.` picks Евгеній
# Петровичъ out of them on its own.
NAME_INITIALS = re.compile(r"((?:[А-ЯЀ-ЏІѲѴ]\.\s*){1,3})$")


def initials_before(text: str, a: int) -> str:
    """Initials printed immediately before a surname, as bare letters."""
    m = NAME_INITIALS.search(text[max(0, a - 14):a])
    return re.sub(r"[^А-ЯЀ-ЏІѲѴ]", "", m.group(1)) if m else ""


# A music credit printed in front of the name: `музыка Пуни`, `съ музыкою
# Ц. Пуни`, `музыка соч. Адама и Пуни`, `Музыка г. Пуни`. Only names,
# initials, `соч.`, `г.`/`гг.` and `и`/commas may stand between the cue and
# the surname -- a clause break or a quotation ends the credit, so
# `вдохновившись музыкой «Карнавала» Шумана` does not reach past the title.
# The noun itself only -- not `музыкальный`, which names the critic's journal.
MUSIC_CUE = re.compile(r"(?:музык(?:а|и|у|ой|ою|ѣ)(?![а-яѣ])|муз\.|композитор[а-яѣ]*|инструментов[а-яѣ]*)", re.I)
CREDIT_GAP = re.compile(
    r"^(?:\s|,|и\b|соч\.|г\.|гг\.|(?:[А-ЯЀ-ЏІѲѴ]\.)|[А-ЯЀ-ЏІѲѴ][\w'’-]*\.?)*$")


def music_cue_before(text: str, a: int) -> bool:
    """Whether the surname at `a` is credited with music by the words before it."""
    window = text[max(0, a - 90):a]
    cues = list(MUSIC_CUE.finditer(window))
    if not cues:
        return False
    return bool(CREDIT_GAP.match(window[cues[-1].end():]))


# Person links read off the scan, one mention at a time, for what no rule can
# safely decide: a credit worded too loosely for MUSIC_CUE (`музыка балета соч.
# Цезаря Пуни`), or a pupil in a `в-цы` list who is in no roster. Keyed by
# block, surface and the surface's occurrence in that block, so a correction
# that shifts character offsets elsewhere in the block cannot misdirect it.
# An empty person_id means "leave unlinked". Every row must find its mention:
# a row that matches nothing means the text moved, and is an error.
MENTION_LINKS = Path("docs/eval/review_mention_links.csv")
# The same for WORK mentions, keyed by work_id (RG, 2026-10-23: the 1892-93
# review's «Волшебная флейта или Танцовщики по неволѣ» -> Волшебная флейта).
WORK_MENTION_LINKS = Path("docs/eval/review_work_mention_links.csv")
# Blocks RG ruled to describe an EARLIER performance (a quoted old cast). With
# scope `whole`, no performer in the block is the season's person of that name.
HISTORICAL_PASSAGES = Path("docs/eval/review_historical_passages.csv")
CREATOR_CUE = re.compile(
    r"соч[.и]|сочин|музык|декорац|художник|кисти|балетмейстер|поставлен|"
    r"режиссер|либретт|программ|машин|костюм|аксессуар|рисунк|автор|капельмейстер|"
    r"дирижер|оркестр|композитор", re.I)
_STOP = re.compile(r"[.;](?=\s+[А-ЯЁѢІѲA-Z«„])")


def sentence_tail(window: str) -> str:
    """The part of `window` after the last sentence end: . or ; before a
    capital, unless the word before it is a short abbreviation or an initial
    (соч., г., М., др.), which must not cut «соч. Сень-Жоржа» off its cue."""
    start = 0
    for x in _STOP.finditer(window):
        word = re.search(r"([^\s(]*)$", window[:x.start()]).group(1)
        if x.group() == ";" or len(word) > 4:
            start = x.end()
    return window[start:]


# A review's author line: initials and a surname in capitals, alone in a short
# block, perhaps with a pseudonym in brackets -- «А. ЛЕВИНСОНЪ.», «В. СВѢТЛОВА.»,
# «Э. А. СТАРКА (ЗИГФРИДА).», «Н. Н. ТАМАРИНА (ОКУЛОВА).» (from 1908-09 on). The
# critics are not on the staff lists; «А. ЛЕВИНСОНЪ» had been linked to the dancer
# Анна Левинсонъ 1-я (ranked-link audit L131). A name there is left unlinked.
BYLINE_BLOCK = re.compile(
    r"^\s*(?:[А-ЯЁЀ-ЏЪѢІѲѴ]\.\s*){1,3}[А-ЯЁЀ-ЏЪѢІѲѴ][А-ЯЁЀ-ЏЪѢІѲѴ'’-]{2,}"
    r"(?:\s*\([А-ЯЁЀ-ЏЪѢІѲѴа-яёѣіѳѵъ'’ -]+\))?\.?\s*$")


def byline_guard(ms: list[dict]) -> int:
    n = 0
    for m in ms:
        if m.get("mention_type") == "person" and m.get("entity_id"):
            m["entity_id"] = ""
            m["link_method"] = m["link_method"] + "+byline"
            m["link_confidence"] = "unlinked"
            m["rank_reason"] = "author line (BYLINE_BLOCK)"
            n += 1
    return n


def whole_old_cast_blocks(path: Path = HISTORICAL_PASSAGES) -> set[str]:
    if not path.exists():
        return set()
    with open(path, encoding="utf-8") as f:
        return {r["block_id"] for r in csv.DictReader(f) if r.get("scope") == "whole"}


def old_cast_guard(ms: list[dict], text: str, lex: "Lexicon") -> int:
    """Unlink matcher-made PERFORMER links in a block ruled a quoted old cast.

    2026-11-28 (RG: "Yes, build it"): the old-cast rulings were written as
    per-mention rows, so a mention that was a TIE at the time got none, and a
    later matcher change that resolved the tie re-linked an old-cast performer
    to the season's namesake (six such links, e.g. «Гельцеръ» in the 1879
    «Млада» cast -> Екатерина, born 1876). This makes the block's ruling hold
    for every mention, whatever the matcher does. Kept: creators (a creator
    cue earlier in the same sentence: соч., музыка, декораціи, балетмейстеръ
    ...), composers, people on no company or graduate list (designers,
    machinists, props), and anyone whose printed initials match («М. М.
    Петипа»). (2026-11-29: the exemption was "on no company or graduate list",
    which let «Евгеніи Соколовой» and «Леоновъ» in the 1879 «Млада» cast through;
    it is now "known only from the production lists".)
    review_mention_links.csv rulings are applied afterwards and win,
    so the right people RG kept in an old cast stay linked.
    """
    n = 0
    for m in ms:
        pid = m.get("entity_id")
        if m.get("mention_type") != "person" or not pid:
            continue
        meta = lex.person_meta.get(pid, {})
        secs = set(meta.get("sections") or ())
        # composers, and people known only from the production lists (designers,
        # machinists, props) are creators; anyone else may be an old-cast performer
        if meta.get("composer") or (secs and secs <= {"ProductionTeam"}):
            continue
        a = int(m["char_start"])
        if CREATOR_CUE.search(sentence_tail(text[max(0, a - 160):a])):
            continue
        ini = initials_before(text, a).replace("Ѳ", "Ф")
        mine = initials_of(meta.get("display") or "").replace("Ѳ", "Ф")
        forms = [f for f in {ini, ini[1:] if ini.startswith("Г") else ini} if f]
        if mine and any(mine.startswith(f) or f.startswith(mine) for f in forms):
            continue
        m["entity_id"] = ""
        m["link_method"] = m["link_method"] + "+old-cast-guard"
        m["link_confidence"] = "unlinked"
        m["rank_reason"] = "quoted old cast (review_historical_passages.csv, scope whole)"
        n += 1
    return n


def apply_mention_links(rows: list[dict], path: Path = MENTION_LINKS,
                        mention_type: str = "person", id_col: str = "person_id",
                        method: str = "scan-verified") -> None:
    if not path.exists():
        return
    with open(path, encoding="utf-8") as f:
        links = list(csv.DictReader(f))
    seen: collections.Counter = collections.Counter()
    index: dict[tuple[str, str, int], dict] = {}
    for m in rows:
        if m.get("mention_type") != mention_type:
            continue
        k = (m["block_id"], m["surface"])
        index[(k[0], k[1], seen[k])] = m
        seen[k] += 1
    missing = []
    for ln in links:
        key = (ln["block_id"], ln["surface"], int(ln["occurrence"]))
        m = index.get(key)
        if m is None:
            missing.append(key)
            continue
        m["entity_id"] = ln[id_col]
        m["link_method"] = method
        m["link_confidence"] = "high" if ln[id_col] else "unlinked"
        m["rank_reason"] = str(path)
    if missing:
        raise SystemExit(f"{path}: {len(missing)} row(s) match no mention -- "
                         f"re-check the scan: {missing[:5]}")
    print(f"  + {len(links)} {method} mention links ({path})")


def initials_of(display: str) -> str:
    """Initials of a person's given names, from `Family, Имя Отчество`."""
    _, _, given = (display or "").partition(",")
    return "".join(w[0] for w in re.findall(r"[А-ЯЀ-ЏІѲѴ][\w.]*", given))


def scan_block(text: str, block_type: str, lex: Lexicon,
               season: str = "", genre: str = "",
               city: str = "") -> tuple[list[dict], list[dict]]:
    """Mentions and unknown-name flags for one block of reflowed text."""
    mentions: list[dict] = []
    unknown: list[dict] = []
    claimed: set[tuple[int, int]] = set()

    def overlaps(a: int, b: int) -> bool:
        return any(not (b <= s or a >= e) for s, e in claimed)

    def emit(kind: str, a: int, b: int, ids: list[str], method: str,
             conf: str, evidence: str) -> None:
        claimed.add((a, b))
        eid = ids[0] if len(ids) == 1 else ""
        why = ""
        if kind == "work" and len(ids) > 1:
            # a printed title names the work, not one of its act records
            parents = [i for i in ids
                       if not lex.work_meta.get(i, {}).get("is_excerpt")]
            if len(parents) == 1:
                eid, method, why = parents[0], method + "+parent-work", "parent-work"
            elif len(parents) > 1 and genre == "Ballet":
                # Different art forms are deliberately different works here, so
                # `Донъ-Кихотъ [бал.]` and `Донъ-Кихотъ [героич. ком.]` are two
                # rows -- and inside a ballet review the ballet is the one meant.
                bal = [i for i in parents if is_ballet_work(lex.work_meta.get(i, {}))]
                if len(bal) == 1:
                    eid, method, why = bal[0], method + "+ballet-genre", "ballet-genre"
                else:
                    ids = parents
        if (kind == "work" and method.startswith("bare") and genre == "Ballet"
                and eid and not is_ballet_work(lex.work_meta.get(eid, {}))):
            # An unquoted word in a ballet review that happens to be a play's or
            # an opera's title is almost always a part or an ordinary word:
            # «Король», «Зигфридъ», «Робертъ», «Зима», «Друзья» (#159 work
            # linking, step 3, 2026-10-23). The candidates are kept; the link is not.
            eid, why = "", "bare-not-ballet"
        if kind == "person" and evidence.strip().lower() in PUPIL_HON and season:
            # in the company this season or any earlier one: a pupil cannot
            # have been a member already
            # -- except someone on THIS season's graduate list, who is still a
            # pupil here even if the company list already carries the name
            # (2026-11-29: Барашъ, Сѣдова, Масловъ were dropped as adults)
            adults = [i for i in ids
                      if any(s2 <= season for s2 in
                             getattr(lex, "company_seasons", {}).get(i, ()))
                      and (i, season) not in getattr(lex, "graduate_by_season", set())]
            if adults:
                ids = [i for i in ids if i not in adults]
                eid = ids[0] if len(ids) == 1 else ""
                why = "pupil-guard"
                if not ids:
                    method, conf = method + "+pupil-guard", "unlinked"
        if kind == "person" and len(ids) > 1:
            surf = text[a:b]
            hint = "" if re.search(r"\d", surf) else ordinal_after(text, b)
            pick, margin, why = rank_candidates(ids, surf, evidence, season,
                                                lex, initials_before(text, a), genre,
                                                city, music_cue_before(text, a),
                                                ord_hint=hint,
                                                context=text[max(0, a - 200):b + 40])
            # a decisive margin resolves; a tie leaves the candidate list standing
            if margin >= 4:
                eid, method = pick, method + "+ranked"
                # the print asked for an ordinal the chosen person does not
                # carry -- usually a roster gap, so do not present it as firm
                conf = "low" if "ordinal-absent" in why else "medium"
            else:
                why = f"tie(margin={margin})"
        if kind == "person" and eid:
            # A resolution whose gender CONTRADICTS the honorific is not a match
            # -- it is evidence that this family's other member is missing from
            # research.person. `Г-жа Галактіонова` resolving to `Галактіоновъ,
            # Павелъ Георгіевичъ` is a roster gap, not a link. Checked after
            # ranking as well as before it, because a family present only in one
            # gender can hold several same-gender candidates (Балашова x3) and
            # the ranker then penalises them all equally and still picks one.
            want_g = surface_gender(text[a:b], evidence)
            meta = lex.person_meta.get(eid)
            got_g = (meta or {}).get("gender")
            if want_g and got_g and want_g != got_g:
                # Inside an honorific LIST, a contradiction means the list has
                # moved on to the other gender, not that someone is missing:
                # the print writes `г-жи A, B, Медалинскій` and lets the
                # honorific lapse. Медалинскій resolves correctly ~60 times
                # under `гг.`/`г.` and was flagged exactly once, here. So the
                # honorific is dropped as evidence and the match stands, rather
                # than being reported as an absent person.
                # ...but ONLY when the surface's own morphology agrees with
                # the entity, so that just the honorific is out of step.
                # `Медалинскій` is masculine by its ending and matches a
                # masculine entity -- only `г-жи` disagrees, so the honorific
                # lapsed. `Ефремова` is feminine by its ending AND by its
                # honorific, and matches a masculine entity: that is a real
                # contradiction and a genuinely absent woman, not a lapse.
                surf_morph = canon_gender(text[a:b].strip())
                if method.startswith("honorific-list") and surf_morph == got_g:
                    why, conf = "honorific lapsed in list", "medium"
                else:
                    unknown.append({
                        "surface": text[a:b], "normalised": fold(text[a:b]),
                        "evidence": f"{evidence} (db has {meta['family']})",
                        "rule": "gender-contradiction"})
                    eid, why, conf = "", "gender-contradiction", "low"
        mentions.append({
            "mention_type": kind, "char_start": a, "char_end": b,
            "surface": text[a:b], "normalised": fold(text[a:b]),
            "entity_id": eid,
            "candidates_n": len(ids),
            "candidate_ids": "|".join(ids),
            "link_method": method, "link_confidence": conf,
            "evidence": evidence, "rank_reason": why,
        })

    # 1. work titles -- explicitly marked by guillemets, so highest precision
    for m in QUOTED.finditer(text):
        inner = m.group(1).strip()
        a, b = m.start(1), m.end(1)
        key = key_of(inner).strip(" .,;:!?")
        ids = lex.work.get(key, [])
        if not ids:
            for alt in title_forms(inner):
                if alt in lex.work:
                    ids = lex.work[alt]
                    key = alt
                    break
        alt_method = ""
        if not ids and lex.work_quoted.get(key):
            ids = lex.work_quoted[key]
        if not ids:
            # «Сатанилла или Любовь и адъ»: the works its halves name. A comma
            # splits too («Катарина, дочь разбойника»), but only into a ballet:
            # «Лѣсъ, покрытый снѣгомъ» is a scene, not the comedy «Лѣсъ».
            halves = alt_title_parts(inner)
            comma = not halves and inner.count(", ") == 1
            if comma:
                halves = inner.split(", ")[:1]
            found: list[str] = []
            for h in halves:
                hk = key_of(h).strip(" .,;:!?")
                hit = (lex.work.get(hk) or lex.work_quoted.get(hk)
                       or next((lex.work[f] for f in title_forms(h) if f in lex.work), []))
                for w in hit:
                    if comma and not is_ballet_work(lex.work_meta.get(w, {})):
                        continue
                    if w not in found:
                        found.append(w)
            if found:
                ids, alt_method = found, "quoted-alt-title"
        if not ids:
            sq = squash(inner)
            if sq and lex.work_squashed.get(sq):
                emit("work", a, b, lex.work_squashed[sq], "quoted-squashed",
                     "medium", "«…»")
                continue
            st = stem_key(inner)
            if st and lex.work_stemmed.get(st):
                emit("work", a, b, lex.work_stemmed[st], "quoted-stemmed",
                     "medium", "«…»")
                continue
        if ids and alt_method:
            emit("work", a, b, ids, alt_method if len(ids) == 1 else alt_method + "-ambiguous",
                 "medium", "«…»")
        elif ids:
            emit("work", a, b, ids, "quoted-exact" if len(ids) == 1 else "quoted-ambiguous",
                 "high", "«…»")
        elif DANCE_NUMBER.match(inner.strip()):
            emit("dance_number", a, b, [], "quoted-dance-number", "high", "«…»")
        else:
            emit("work", a, b, [], "quoted-unresolved", "medium", "«…»")

    # 2. roles -- only where the cast-list grammar supplies them
    if block_type in ("cast_list", "enumerated_list") or "—" in text or "–" in text:
        for m in ROLE_PERF.finditer(text):
            role_s, perf_s = m.group(1).strip(), m.group(2).strip()
            rk = key_of(role_s).strip(" .,;:")
            if rk in lex.role and not overlaps(m.start(1), m.end(1)):
                emit("role", m.start(1), m.end(1), lex.role[rk],
                     "cast-list", "high", "role—performer")

    # 3. people -- honorific-anchored list spans
    # After «;» the honorific's evidence (gender, pupil status) stops counting
    # once a name CONTRADICTS it (2026-11-29, docs/eval/link_faults_2026-11-29):
    # «г-жи … Павлова 1-я; Легатъ 1-й, Легатъ 3-й, Кшесинскій 2-й» -- the men
    # after a list of women, read as women (ranked-link audit L100). A semicolon
    # alone is not enough: in «гг. …; Тихомировъ 2-й, Царманъ» the men simply
    # continue, and in a cast list «…—г-жа Андерсонъ; Симонъ» the next item is a
    # role. The list itself runs on either way, so spans, surfaces and the
    # review_mention_links.csv keys stay as before.
    for h in HONORIFIC.finditer(text):
        pos = h.end()
        consumed = 0
        hon = h.group(1).strip()
        after_semi = False
        while pos < len(text) and consumed < 40:
            t = TOKEN.match(text, pos)
            if not t or not CAP.search(t.group()):
                break
            a, b = t.start(), t.end()
            o = ORDINAL.match(text, b)
            if o:
                b = o.end()
            # A bare-digit ordinal (BARE_ORD) still ends the list here: stepping
            # over it lengthens later spans and orphans 25 review_mention_links.csv
            # rows (2026-11-28; docs/eval/ranked_link_audit_2026-11-28/ordinal_fix.md).
            key = key_of(t.group())
            if overlaps(a, b):
                # already matched by the quoted-title or cast-list pass; an
                # overlapping token is not evidence of an unknown name, and
                # falling through to the unknown branch here manufactured one
                # (Зюльме, Монна, Матильда are all IN the role dictionary)
                consumed += 1
                pos = b
                glue = HONORIFIC_GLUE.match(text, pos)
                if not glue:
                    break
                if ";" in glue.group():
                    after_semi = True
                pos = glue.end()
                continue
            if after_semi and hon and contradicts_honorific(text[a:b], hon):
                hon = ""
            ids = lex.person.get(key, [])
            if ids:
                emit("person", a, b, ids, "honorific-list", "high", hon)
            elif key in lex.theater and theater_ok(lex, lex.theater[key], text, b):
                # `артистовъ Императорскихъ Московскихъ театровъ` sits inside an
                # honorific span but names an institution, not a person
                emit("theater", a, b, lex.theater[key], "honorific-span-institution",
                     "medium", h.group(1).strip())
            elif key in lex.role:
                emit("role", a, b, lex.role[key], "honorific-span-role",
                     "medium", h.group(1).strip())
            elif key not in STOP_CAPS and len(key) >= 3:
                unknown.append({"surface": text[a:b], "normalised": key,
                                "evidence": h.group(1).strip(),
                                "rule": "honorific-anchored"})
                claimed.add((a, b))
            consumed += 1
            pos = b
            glue = HONORIFIC_GLUE.match(text, pos)
            if not glue:
                break
            if ";" in glue.group():
                after_semi = True
            pos = glue.end()

    # 4. people, works and institutions -- bare capitalised tokens
    for t in TOKEN.finditer(text):
        a, b = t.start(), t.end()
        if overlaps(a, b) or not CAP.search(t.group()):
            continue
        key = key_of(t.group())
        if key in STOP_CAPS or len(key) < 3:
            continue
        initial_led = bool(INITIALS.search(text[max(0, a - 12):a]))
        if key in lex.theater and theater_ok(lex, lex.theater[key], text, b):
            emit("theater", a, b, lex.theater[key], "bare", "medium", "")
        elif key in lex.person:
            if is_sentence_initial(text, a) and not initial_led:
                emit("person", a, b, lex.person[key], "bare-sentence-initial",
                     "low", "sentence start")
            else:
                # inside a list a pupil word introduces («воспитанницы …
                # Новикова, Токарева», «в-ки … Монаховъ»): the pupil guard and
                # the word's gender apply, as for an honorific (2026-11-29)
                pupil = "" if initial_led else pupil_list_intro(text, a)
                if pupil and contradicts_honorific(text[a:b], pupil):
                    # pupil status survives, gender does not
                    pupil = "восп." if pupil in PUPIL_HON else ""
                if pupil:
                    emit("person", a, b, lex.person[key],
                         "bare+pupil-list" if pupil in PUPIL_HON else "bare+list",
                         "medium", pupil)
                else:
                    emit("person", a, b, lex.person[key], "bare",
                         "high" if initial_led else "medium",
                         "preceded by initials" if initial_led else "")
        elif key in lex.work:
            emit("work", a, b, lex.work[key], "bare", "medium", "")
        elif initial_led:
            unknown.append({"surface": text[a:b], "normalised": key,
                            "evidence": text[max(0, a - 12):a].strip(),
                            "rule": "follows-initials"})
    return mentions, unknown


# RG's original statement of purpose named "musical numbers" alongside people,
# ballets and roles. These are those: individual dance numbers, named in French,
# which are not works in research.work and should not be reported as unresolved
# ones. They are a population with no table yet, like composers were.
DANCE_NUMBER = re.compile(
    r"^(pas\b|grand pas|scène|scene|valse|variation|coda|adagio|galop|"
    r"mazurka|czardas|csardas|tarantelle|divertissement|entrée|ballabile|"
    r"danse|polka|bolero|boléro|jota|saltarelle|pizzicato)", re.I)

BALLET_CONTEXT = re.compile(
    r"балет|танц|пляск|дивертисм|кордебалет|балерин|хореограф|pas\b|балетмейстер",
    re.I)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reviews-dir", required=True, type=Path)
    ap.add_argument("--db", required=True, type=Path)
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--genre", default="Ballet")
    ap.add_argument("--seasons", default="",
                    help="comma-separated, for a smoke test; default all")
    ap.add_argument("--limit-pages", type=int, default=0)
    a = ap.parse_args()

    lex = build_lexicon(a.db)
    n_forms = len(lex.person)
    print(f"  + {getattr(lex, 'n_variant_spellings', 0):,} roster variant spellings indexed")
    print(f"  + {getattr(lex, 'n_curated_variants', 0):,} scan-verified review variants "
          f"(docs/eval/review_person_variants.csv)")
    print(f"lexicon: {n_forms:,} person forms from {len(lex.person_meta):,} persons, "
          f"{len(lex.work):,} work forms from {len(lex.work_meta):,} works, "
          f"{len(lex.role):,} roles, {len(lex.theater):,} institution forms")

    with open(a.reviews_dir / "review_page.csv", encoding="utf-8") as f:
        pages = {r["page_id"]: r for r in csv.DictReader(f)}
    want = {s.strip() for s in a.seasons.split(",") if s.strip()}
    keep = {pid: p for pid, p in pages.items()
            if (not a.genre or p["genre"] == a.genre)
            and (not want or p["season"] in want)}
    if a.limit_pages:
        keep = dict(sorted(keep.items())[:a.limit_pages])

    # Blocks belonging to the review on the OTHER side of a shared printed
    # page. The bilingual layer has dropped these since 2026-10-06; the
    # mention layer had not, so names from a drama notice sitting above a
    # ballet heading were being attributed to the ballet review's season and
    # genre -- "Г. Петровскій въ роли судебнаго слѣдователя", out of the
    # Tolstoy/Meyerhold column, counted as a 1910-11 Moscow ballet person.
    # One rule now, in pipeline/review_sections.py.
    foreign_blocks = foreign_block_ids(a.reviews_dir)
    conts = cross_block_continuations(a.reviews_dir)
    print(f"  words split across blocks: {len(conts)} block(s) read on into the next")

    rows: list[dict] = []
    unknowns: list[dict] = []
    n_blocks = n_foreign = 0
    old_cast = whole_old_cast_blocks()
    n_guarded = 0
    n_byline = 0
    with open(a.reviews_dir / "review_block.csv", encoding="utf-8") as f:
        for b in csv.DictReader(f):
            page = keep.get(b["page_id"])
            if not page:
                continue
            if b["block_id"] in foreign_blocks:
                n_foreign += 1
                continue
            raw = b["text"] or b["caption_text"] or ""
            if not raw.strip():
                continue
            text = reading_text(raw, conts.get(b["block_id"], ("", ""))[0] if b["text"] else "")
            n_blocks += 1
            ms, us = scan_block(text, b["block_type"], lex, page["season"],
                                page["genre"], page["city"])
            if b["block_id"] in old_cast:
                n_guarded += old_cast_guard(ms, text, lex)
            if BYLINE_BLOCK.match(raw):
                n_byline += byline_guard(ms)
            ballet_ctx = bool(BALLET_CONTEXT.search(text))
            for m in ms:
                m.update(page_id=b["page_id"], block_id=b["block_id"],
                         season=page["season"], city=page["city"])
                rows.append(m)
            for u in us:
                u.update(page_id=b["page_id"], block_id=b["block_id"],
                         season=page["season"], city=page["city"],
                         ballet_context=ballet_ctx)
                unknowns.append(u)

    print(f"  old-cast guard: {n_guarded} performer link(s) left unlinked in "
          f"{len(old_cast)} whole old-cast blocks ({HISTORICAL_PASSAGES})")
    print(f"  author lines: {n_byline} person link(s) left unlinked")
    apply_mention_links(rows)
    # RG's decisions and the checked worklist, not scan reads: labelled "curated"
    apply_mention_links(rows, WORK_MENTION_LINKS, "work", "work_id", "curated")

    a.out_dir.mkdir(parents=True, exist_ok=True)
    mcols = ["mention_type", "season", "city", "page_id", "block_id",
             "char_start", "char_end", "surface", "normalised", "entity_id",
             "candidates_n", "candidate_ids", "link_method", "link_confidence",
             "evidence", "rank_reason"]
    # the joins, for build_reviews_duckdb (entities.review_block_continuation), which the assertion and credit
    # readers use to build the same reading text the offsets point into
    with open(a.out_dir / "review_block_continuation.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["block_id", "next_block_id", "continuation"])
        for bid, (cont, nxt) in sorted(conts.items()):
            w.writerow([bid, nxt, cont])
    with open(a.out_dir / "review_mention.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=mcols)
        w.writeheader()
        w.writerows(rows)

    agg: dict[str, dict] = {}
    for u in unknowns:
        e = agg.setdefault(u["normalised"], {
            "normalised": u["normalised"], "surface_examples": set(),
            "n": 0, "seasons": set(), "rules": set(), "ballet_context_n": 0})
        e["surface_examples"].add(u["surface"])
        e["n"] += 1
        e["seasons"].add(u["season"])
        e["rules"].add(u["rule"])
        e["ballet_context_n"] += 1 if u["ballet_context"] else 0
    with open(a.out_dir / "review_mention_unknown.csv", "w", newline="",
              encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["normalised", "occurrences", "ballet_context_occurrences",
                    "seasons", "rules", "surface_examples"])
        for e in sorted(agg.values(), key=lambda x: -x["n"]):
            w.writerow([e["normalised"], e["n"], e["ballet_context_n"],
                        " ".join(sorted(e["seasons"])), "|".join(sorted(e["rules"])),
                        " | ".join(sorted(e["surface_examples"])[:5])])

    # An unresolved title that is one or two letters away from a real work is a
    # candidate TRANSCRIPTION error, not a missing work. Reported, never
    # applied: a near-miss has to be checked against the scan, and this corpus
    # spells the same thing several ways on purpose.
    import difflib
    canon = {m["title"]: wid for wid, m in lex.work_meta.items()}
    folded_canon = {key_of(t): t for t in canon}
    near: list[tuple] = []
    seen_unres: dict[str, int] = collections.Counter(
        r["surface"] for r in rows if r["link_method"] == "quoted-unresolved")
    for surf, n in seen_unres.items():
        k = key_of(surf)
        if len(k) < 5:
            continue
        hit = difflib.get_close_matches(k, folded_canon.keys(), n=1, cutoff=0.82)
        if hit and hit[0] != k:
            near.append((n, surf, folded_canon[hit[0]],
                         round(difflib.SequenceMatcher(a=k, b=hit[0]).ratio(), 3)))
    near.sort(key=lambda x: (-x[0], -x[3]))
    side = a.out_dir / "review_title_candidate_misreads.csv"
    with open(side, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["occurrences", "printed_in_review", "closest_known_work",
                    "similarity"])
        w.writerows(near)

    # Work rows that a single printed title cannot choose between, and that
    # differ only in spelling -- `Привалъ кавалеріи` / `Привалъ кавалерія`
    # (59 appearances vs 1), `Фея куколъ` / `Фея куколь` (54 vs 3). These are
    # consolidation questions for the entity layer, not matching questions, so
    # they are reported rather than settled by a prominence guess.
    dup_rows: list[tuple] = []
    seen_sets: set[tuple] = set()
    for r in rows:
        if r["mention_type"] != "work" or r["entity_id"] or r["candidates_n"] < 2:
            continue
        ids = tuple(sorted(i for i in (r["candidate_ids"] or "").split("|") if i))
        if not ids or ids in seen_sets:
            continue
        seen_sets.add(ids)
        metas = [lex.work_meta.get(i, {}) for i in ids]
        genres = [(m.get("genre") or "-") for m in metas]
        # Candidates differing only in SPELLING are consolidation candidates;
        # candidates differing in GENRE are the deliberate "different art forms
        # are different works" policy (Карменъ is both оп. and бал.) and must
        # not be merged. Saying which is which keeps this list actionable.
        kind = ("spelling-variant?" if len(set(genres)) == 1
                else "art-form split (deliberate)")
        dup_rows.append((
            r["surface"], kind, len(ids),
            " | ".join(f"{m.get('title') or '?'} [{g}]"
                       for m, g in zip(metas, genres)),
            "|".join(ids)))
    dup_path = a.out_dir / "review_work_consolidation_candidates.csv"
    with open(dup_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["printed_in_review", "verdict", "n_candidates",
                    "colliding_rows", "work_ids"])
        w.writerows(sorted(dup_rows, key=lambda x: (x[1], -x[2])))

    by_type = collections.Counter(r["mention_type"] for r in rows)
    by_method = collections.Counter(r["link_method"] for r in rows)
    resolved = sum(1 for r in rows if r["entity_id"])
    ambiguous = sum(1 for r in rows if r["candidates_n"] > 1)
    unres = sum(1 for r in rows if r["candidates_n"] == 0)
    print(f"\n{len(keep):,} pages | {n_blocks:,} blocks -> {len(rows):,} mentions")
    if n_foreign:
        print(f"  ({n_foreign} block(s) skipped as a neighbouring review's "
              f"run-on across a shared page)")
    print(f"  resolved to one entity : {resolved:,} ({100*resolved/max(len(rows),1):.1f}%)")
    print(f"  ambiguous (>1 candidate): {ambiguous:,}")
    print(f"  unresolved (0)         : {unres:,}")
    print("\n  by type:   " + "  ".join(f"{k} {v:,}" for k, v in by_type.most_common()))
    print("  by method: " + "  ".join(f"{k} {v:,}" for k, v in by_method.most_common()))
    print(f"\nunknown names: {len(agg):,} distinct forms, "
          f"{sum(e['n'] for e in agg.values()):,} occurrences "
          f"-> {a.out_dir / 'review_mention_unknown.csv'}")
    print(f"work-consolidation candidates: {len(dup_rows):,} collision sets "
          f"-> {dup_path}")
    print(f"candidate title misreads: {len(near):,} forms "
          f"({sum(n for n, *_ in near):,} occurrences) -> {side}")
    print("  NOT applied -- each needs checking against the scan")


if __name__ == "__main__":
    main()
