"""Turn review cast lists into dated performer -> role -> work assertions.

This is the join the whole Season Review track exists to make. Stated plainly:

- the **spiski** record performer -> work -> role, season-scoped, with **no date**
  (`raw.person_entry_credit`, 10,718 rows carrying a `role_name`)
- the **Repertoire** records what played on a **date**, with **no role**
- the **reviews** carry both, in prose: `21-го ноября ... Пахита ...
  Пахиты—г-жа Замбелли`

So the reviews supply the missing edge. Two things come out of that, and they are
the same computation:

**1. Disambiguation by evidence rather than heuristic.** `Петипа` appears 605
times with 9 candidates, all genuine members of the Petipa family, and no amount
of gender/season/ordinal ranking separates them. But the spiski already say
*which* Petipa danced *which* role in *which* season -- `Петипа 1-я, Марія
Маріусовна` as Войслава in «Млада», 1896-97. A review printing
`Войслава—г-жа Петипа` in 1896-97 therefore resolves to her, on record, not on
a guess. This signal reaches the ~6,354 person mentions that sit in a block
alongside a role.

**2. The dated assertion itself**, which neither source has alone.

Ambiguity that survives is mostly irreducible: a prose mention like
`балетъ г. Петипа` carries no role, and `Иванова` admits 52 candidates. That is
a property of the printed source, not a gap in the method, so an unresolved
assertion keeps its full candidate list rather than guessing.

Assertions land in `research.review_assertion` -- the research layer, because an
assertion IS a research fact, unlike a mention (which is linkage state and lives
in `entities`). Date handling: a theatrical season opens in late August and
ends by late May, so months Aug-Dec take the season's first year and Jan-Jul
its second.

Usage:
    uv run python pipeline/build_review_assertions.py \
        --reviews-dir outputs/reviews/merged_full \
        --db outputs/reviews/db/imperial_theaters_reviews.duckdb \
        --out outputs/reviews/mentions/review_assertion.csv
"""
from __future__ import annotations

import argparse
import collections
import csv
import re
import sys
from pathlib import Path

import duckdb

sys.path.insert(0, str(Path(__file__).resolve().parent))
from coverage import recall_label  # noqa: E402
from match_review_mentions import (HONORIFIC, build_lexicon,  # noqa: E402
                                   canon_gender, key_of, next_text_blocks, person_gender, reading_text,
                                   reflow, surname_forms, surface_gender)

# The cast-list grammar, `X—Y`, where ONE side is a role and the other a
# performer. Which is which is decided by surname membership rather than by
# position, because the corpus prints both orders:
#
#   роль—performer   `Клодъ Фроло—Гельцеръ`, `судья—Бондыревъ`
#   performer—роль   `Составъ исполнителей былъ слѣдующій: Бессонэ — Галатея`
#
# and because the role half is often LOWERCASE -- `бабушка—Матвѣева`,
# `нотаріусъ—г. Жуляевъ`, `его жена—г-жа Матвѣева`, `владѣлецъ деревни —
# Гельцеръ`. An earlier version required a capital on the left and so dropped
# every descriptive common-noun role, which is a large share of them.
#
# Periods, colons and semicolons stay excluded from both halves: that is what
# keeps a span from crossing a sentence boundary, which produced role values
# like `Яковлевъ. Партію Германа пѣлъ г. Клементьевъ, графа Томскаго`.
PAIR = re.compile(
    r"([^—–\n;.:()»«]{2,60}?)\s*[—–]\s*([^—–\n;.:()»«]{2,60}?)"
    r"(?=[;.,)]|\s+и\s|$)")

# An institutional genitive is not a role: `артистъ Императорскихъ Московскихъ
# театровъ—г. X` has the shape of the cast-list grammar but names an employer.
NOT_A_ROLE = re.compile(
    r"(театр\w*|балета|балетъ|труппы|труппа|училищ\w*|оркестр\w*|"
    r"сцены|сцена|конторы|дирекці\w*|общества)$", re.I)
ROLE_VERB = re.compile(r"\b(пѣл\w*|пел\w*|исполнял\w*|исполнил\w*|танцовал\w*|"
                       r"танцевал\w*|выступал\w*|участвовал\w*|поставил\w*|"
                       r"изображал\w*|приглашен\w*|распредѣлен\w*)\b", re.I)
ROLE_PROSE = re.compile(r"^(роль|роли|парті\w+|въ\s+роли|составъ)\b", re.I)
# `performer—въ роли X` (captions audit 2026-11-30): the role is X; see the pair loop.
V_ROLI = re.compile(r"^въ\s+роли\s+(\S.*)$", re.I)
# Captions print a role with its performer in brackets: `Квазимодо (г. Бекефи)`, `Одетта (г-жа
# Пожицкая)` -- 65 ballet captions, none read before 2026-11-30. CAPTIONS ONLY: in running text a
# bracketed name after a performer is the alternate cast (`Коленъ—г. Гердтъ (г. Литавкинъ)`).
# Group 1 is the role, group 2 the performer; matched on the masked text like PAIR. A bracket
# naming two or more people (`Пастушокъ и пастушка (г-жа Рошъ и г-жа Спрышинская)`) is skipped:
# which name goes with which role is not stated by the punctuation.
CAPTION_ROLE_PAREN = re.compile(
    r"([^—–\n;.:()»«]{2,60}?)\s*\(\s*((?:г-жа|г-жи|г-нъ|гг?․|Г-жа|Гг?․|в-ца|в-къ|восп-ца|восп-къ)"
    r"[^()\n;]{1,50}?)\s*\)")
PAREN_MANY = re.compile(r",|\s+и\s+|г-жи|гг․")
# --- further caption forms (2026-12-10, the 38 captions left unread on 2026-11-30); CAPTIONS ONLY ---
# Roles and a bracket naming as many people, paired in printed order: `Аполлонъ и Флора (г. Фокинъ и
# г-жа Павлова 2-я)`, `Фебъ, Фанурдель и Эсмеральда (г-нъ Мордкинъ, г-жи Сидорова и Ѳедорова 2)`,
# `Louis XV et M-me de Pompadour (…)`. One name on the left and several people in the bracket is a
# number danced by them: `La Sérénade (г-жа Павлова 2-я и г. Фокинъ)`. `Эсмеральда съ матерью (…)`
# states no order and is skipped. The comma form `Рыбакъ и старуха, г. Домашевъ и г-жа Ѳедорова 2 я`
# is read the same way.
CAPTION_GROUP = re.compile(
    r"([^—–\n;.:()»«]{2,80}?)\s*\(\s*((?:г-жа|г-жи|г-нъ|гг?․|Г-жа|Г-жи|Г-нъ|Гг?․)[^()\n;]{1,110}?)\s*\)")
CAPTION_GROUP_COMMA = re.compile(
    r"([^—–\n;.:()»«,]{2,60}?),\s*((?:г-жа|г-нъ|г․|Г-жа|Г-нъ|Г․)[^()\n;]{1,90}?)\s*(?=\.\s*$|$)")
ITEM_SPLIT = re.compile(r",\s*|\s+и\s+|\s+et\s+")
# The name first and the role or dance in the bracket: `Г-жа Вилъ (свита Сильвіи)`, `Г-жа Трефилова
# (Ману)` (a role), `Г-жа Спрышинская и г. Прѣсняковъ (La Scarpetta)` (two or more people: a dance).
CAPTION_PERF_PAREN = re.compile(
    r"((?:Г-жа|Г-жи|Г-нъ|Гг?․|Восп-ца|Восп-къ|В-ца)\s[^—–\n;:.()«»„“]{1,70}?)\s*\.?\s*\(\s*((?!(?:г-жа|г-жи|г-нъ|гг?․|Г-жа|Г-жи|Г-нъ|Гг?․))[^()\n;«»„“][^()\n;«»„“]{1,50}?)\s*\)")
# `въ роли` with the role in quotes or with no dash: `Г-жа Леонова 1-я—въ роли «Любопытства»`,
# `Г-жа Леньяни въ роли Раймонды («Раймонда»)`.
# A plate printed in columns: a row of names, then a row of their roles in brackets in the same order
# (`Г. Гиллертъ  Г-жа Иванова  Г. Ширяевъ  Г. Булгаковъ / (Панталоне). (Чеккина). (Бригелла). (Скарамушъ).`).
CAPTION_COLUMN_ROLES = re.compile(r"((?:\(\s*[^()«»„“\n]{2,40}?\s*\)\.?\s*){2,})")
CAPTION_V_ROLI = re.compile(
    r"((?:Г-жа|Г-нъ|Г․)\s[^—–\n;:.()«»]{1,40}?)\s*[—–]?\s*въ\s+роли\s+[«„]?([^()«»„“\n;.]{2,40}?)[»“]?\s*(?=[(.]|$)")
# In a caption the role usually runs straight into the work in brackets: `Г. Гельцеръ—въ роли Марцелины
# («Тщетная предосторожность», …)`. PAIR's halves may not end at «(», so it never matched them. In
# CAPTIONS ONLY the pair may also end before «(» or «« (body cast lists are left exactly as they were).
PAIR_CAPTION = re.compile(
    r"([^—–\n;.:()»«]{2,60}?)\s*[—–]\s*([^—–\n;.:()»«]{2,60}?)"
    r"(?=[;.,)]|\s*[(«]|\s+и\s|$)")
# a conjunction fragment or a bare number is a piece of a list, not a role
ROLE_FRAGMENT = re.compile(r"^(и|а|но|же|съ|также)\s|^\d+\s*$|^и\s*\d", re.I)
# a music or authorship attribution rides the same dash: `Кякштъ — музыка
# варьяціи соч. …` is a credit, not a cast entry
ROLE_ATTRIBUTION = re.compile(r"\b(муз\.|музыка|соч\.|сочин\w*|балетмейстер\w*|"
                              r"декорац\w*|костюм\w*|дириж\w*)", re.I)
# A craft credit rides the dash too, with the craft word on the NAME side:
# `Аксессуары — работы художника-скульптора П. П. Каменскаго`, `женскіе —
# костюмершей Офицеровой`, `Колонный залъ дворца—художника Г. И. Голова`. Those
# are credits (research.review_credit), not cast; RG 2026-10-26: "yes, remove
# the 19 rows".
CRAFT_SIDE = re.compile(r"художник\w*|(?<![а-яѣ])работ[ыѣ](?![а-яѣ])|декорац\w*|(?<![а-яѣ])кисти|"
                        r"эскиз\w*|костюмер\w*|скульптор\w*|машинист\w*", re.I)
# Instrument solos, RG 2026-10-22: "keep the instrument solos as their own kind
# of statement. that's neat data!" Reviews print who played the solos in a
# ballet: `Исполняли соло: на скрипкѣ — г. Крейнъ; на віолончели — г.
# Аспергеръ; на арфѣ — г. Омъ`. The cast-pair grammar caught only the 13 of
# these whose honorific has no period (`г-нъ`, `г-жа`) -- PAIR stops at the
# period of `г.` -- and filed them as roles. They now go to their own table,
# research.review_solo, read by SOLO below, which allows `г.`, titles
# (`солистъ Его Величества г. Ауэръ`) and two players (`гг. Гордонъ и Беме`).
INSTRUMENT = (r"(?:скрипк|альт|віолончел|виолончел|контрабас|арф|флейт|гобо|"
              r"кларнет|фагот|валторн|вальторн|волторн|корнет|труб|тромбон|литавр|"
              r"селест|челест|роял|фортепіан|фортепиан|фисгармоні|органѣ|цитр|"
              r"гитар|мандолин|балалайк|колокольчик|ксилофон|piccolo|picollo|cornet)")
# `на` may be left out after a comma inside a list: `на скрипкѣ—г. Крюгеръ,
# кларнетѣ—г. …`
SOLO = re.compile(r"(?:\bна\s+|(?<=, )|(?<=,)|(?<=; )|(?<=;))(" + INSTRUMENT + r"[\w\-à]*(?:\s+à\s+\w+)?(?:\s*\([^)]{1,20}\))?)"
                  r"\s*[—–]\s*", re.I)
# a solo the PAIR grammar reads as a role: `на арфѣ`, `Соло на челесто`, or a
# lone instrument in the case `на` governs (`віолончели`, `мандолинѣ`), or
# Latin `cornet-à-piston`. NOT a bare noun: `уланскій корнетъ`, `корнета`,
# `Селестина`, `трубадуръ` are roles.
SOLO_ROLE = re.compile(r"^(?:соло\s+)?на\s+" + INSTRUMENT + r"|^" + INSTRUMENT +
                       r"[\w\-à]*(?:ѣ|и|ахъ)$|^cornet", re.I)
# where the player half of a solo clause stops: `;`, `, на <next instrument>`,
# or a sentence-ending period -- not the period of `г.` / `гг.` or an initial
SOLO_STOP = re.compile(r";|,\s*(?=на\s|" + INSTRUMENT + r")|\.(?=\s+[А-ЯЀ-ЏІѲѴA-Z][а-яѣіѳa-z])|\.$|\n")
SOLO_NOT_END = re.compile(r"(?:^|\s)(?:гг?|г-нъ|г-жа|[А-ЯЀ-ЏІѲѴA-Z])$")

# A dance number the cast-pair grammar reads as a role (RG 2026-10-26: dances
# are their own record, one row per printed occurrence; which occurrences are
# the same number is decided later, with the production worksheets). Built
# from the 330 role strings of review_assertion: pas / variation / adagio /
# valse / mazurka / танецъ / пляска / named national dances / entrée / solo ...
# «Combat …» (2026-12-24, RG): the 1899-00 SP «Жемчужина» list's «3) Combat des coraux et des métaux — г-жи …», a danced number.
DANCE_ROLE = re.compile(
    r"(\bpas\b|^pas|variation|варія|варьяц|adag|адаж|\bcoda\b|^кода|valse|вальс|"
    r"mazur|мазурк|polka|польк|танецъ|танц[ыуа]\b|^танец|пляск|плясковиц|danse|"
    r"галоп|galop|чардаш|csardas|тарантел|tarantel|болеро|bolero|сегидил|лезгин|"
    r"трепак|polonais|полонез|gavotte|гавот|menuet|менуэт|jota|\bsolo\b|^соло(?:\s|$)|"
    r"entrée|entrées|ensemble|ballabile|баллабиле|pizzicato|пиццикато|farandol|"
    r"sarabande|courante|musette|passepied|gigue|жига|matelote|bourrée|contredanse|"
    r"écossaise|кадриль|quadrille|казачок|гопак|краковяк|scène dansante|"
    r"сцена съ танцами|сцена\s+съ\s+танцами|^final\b|finale|^combat\b)", re.I)
# role strings the vocabulary catches that are not dances
DANCE_NOT = re.compile(r"(^солор|соловей|апоѳеоз|постановк)", re.I)
# where a dance's list of dancers ends, on the period-masked text
DANCE_STOP = re.compile(r";|\.(?=\s|$)|[—–]|\n\s*\n")
# a name inside the list that is the composer, not a dancer:
# `Pas de trois—… (музыка соч. А. Гербера)`
DANCE_CREATOR_CUE = re.compile(r"(музык|муз\.|соч\.|сочин|балетм|постав)", re.I)


# A number printed `Name (муз. X)—dancers`: the cast-pair grammar rejects a
# part with a name inside it, so these were lost whole -- «Танецъ Мерседесъ
# (муз. г. Симона)—г-жа Ѳедорова 2-я», «pas de deux (муз. Понкіелли)—г-жа
# Кшесинская и г. Легатъ 1-й» (RG 2026-10-26: composers of numbers).
DANCE_MUSIC_BRACKET = re.compile(
    r"(?P<name>[^\n;.—–()]{2,70}?)\s*\((?P<mus>(?:муз|музык|оркестр|аранж)[^)]{0,100})\)"
    r"\s*[:,]?\s*[—–]\s*")
# the cue that opens a composer phrase, and its role
MUSIC_CUE = re.compile(r"(?P<arr>аранжир\w*|оркестров\w*|инструм\w*\.?)|(?P<mus>муз\.|музык\w*)", re.I)
# where a composer phrase stops: a bracket or dash, `;`, a later `, соч.`
# (choreography: «муз. Штрауса, соч. М. М. Ѳокина»), an arranger cue, `для`
# («музыка Сенъ-Санса для г-жи Павловой 2-й»)
MUSIC_PHRASE_STOP = re.compile(r"[()—–;«]|,\s*(?:соч|инструм|оркестр|аранж)|\s+для\s|\s+въ\s+исполн")
# a capitalised word in a composer phrase that is not a name
MUSIC_NOT_NAME = {"Его", "Величества", "Императорскихъ", "Императорскаго", "Театровъ"}
NAME_TOKEN = re.compile(r"[A-ZА-ЯЀ-ЏІѲѴ][\wЀ-ЏъѣіѳѵЪѢІѲѴ'’\-]+")
NUMBER_LEAD = re.compile(r"^\s*(?:\d+\s*[).]|[а-яa-z]\s*\)|[IVX]+\.)\s*")


def number_window_end(body: str, start: int, limit: int) -> int:
    """End of the printed number that starts at `start`: the next `;`, a
    sentence end, a new numbered item `N)`, or `limit`. Periods of `соч.`,
    `муз.`, `г.` and initials, and anything inside brackets, do not end it."""
    depth = 0
    i = start
    while i < limit:
        ch = body[i]
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif depth == 0:
            if ch == ";":
                return i
            if ch == "." and re.match(r"\.\s+[А-ЯЀ-ЏІѲѴA-Z]", body[i:i + 3]) \
                    and not re.search(r"(?:\bсоч|\bмуз|\bаранж|\bг|\bгг|\b[А-ЯЀ-ЏІѲѴA-Z])$", body[max(0, i - 6):i]):
                return i
            if re.match(r"\s\d+\)\s|\s[а-я]\)\s", body[i:i + 4]):
                return i
        i += 1
    return limit


def is_dance_role(role: str) -> bool:
    return bool(DANCE_ROLE.search(role)) and not DANCE_NOT.search(role)


def solo_span_end(body: str, start: int) -> int:
    """End of the player half of a solo clause that starts at `start`."""
    pos = start
    limit = min(len(body), start + 90)
    while pos < limit:
        m = SOLO_STOP.search(body, pos, limit)
        if not m:
            return limit
        if m.group(0) == "." and SOLO_NOT_END.search(body[start:m.start()]):
            pos = m.end()          # `г. Крейнъ`, `А. Ѳ. Арендсъ`: keep going
            continue
        return m.start()
    return limit


HON_ONLY = re.compile(r"^\s*(г-жа|г-жи|г-жъ|г\.г\.|гг?\.|г-да|г-нъ|в-къ|в-ца|восп-ца|"
                      r"восп-цы|уч-ца|уч-къ|арт\.)\s*", re.I)
# PAIR keeps periods out of both halves so a span cannot cross a sentence --
# but the commonest masculine honorific is `г.`, and until 2026-10-22 that
# rule silently dropped every pair printed `Мутчи—г. Легатъ 1-й`: not one
# assertion had a `г. …` performer (141 had `г-нъ`, 1,509 `г-жа`). These
# periods are not sentence ends, so they are hidden from PAIR -- swapped for a
# same-length placeholder, so every offset still points into the real text.
# Covered: `г.` / `гг.` before a name, and a single-capital initial before
# another capital (`г. Н. Легатъ`, `С. Легатъ`).
NON_SENTENCE_PERIOD = re.compile(
    r"(?:(?<=\bг)|(?<=\bгг)|(?<=\bГ)|(?<=\bГг)|(?<=\b[А-ЯЀ-ЏІѲѴ]))\.(?=\s*[А-ЯЀ-ЏІѲѴ])|(?<=\bг)\.(?=г\.)")
# `г.г.` (= `гг.`, 19 times in the reviews: `цыганъ—г.г. Сидоровъ, …`): its first period is not a sentence end either (2026-12-24, RG).
MASK = "\u2024"   # one dot leader: not `.`, so PAIR's classes let it through


def mask_periods(body: str) -> str:
    return NON_SENTENCE_PERIOD.sub(MASK, body)


# With those periods hidden, a performer half can run back over a title or the
# previous clause: `г. Сампелевъ исполнилъ роль короля, г. Хлюстинъ — принца
# Маріо`, `заслуженная артистка М. Кшесинская—Аспичія`. Before, the period of
# `г.` / `М.` cut it short by accident. So when a half is not a performer as a
# whole, its TAIL is tried -- but only a tail that opens with an honorific or an
# initial, or follows a comma, so plain prose does not start yielding names.
PERFORMER_TAIL = re.compile(
    r"(?:^|(?<=[\s,]))((?:г\u2024г\u2024|гг?\u2024|Гг?\u2024|г-нъ|г-жа|г-жи|г-да|в-къ|в-ца|в-цы|"
    r"восп-ц\w*|восп-къ|воспитанниц\w*|воспитанник\w*|[А-ЯЀ-ЏІѲѴ]\u2024)\s*"
    r"(?:[А-ЯЀ-ЏІѲѴ]\u2024\s*)*[А-ЯЀ-ЏІѲѴ][^\s,]*(?:\s+\d+(?:-[йяе]\S*)?)?)\s*$")
COMMA_TAIL = re.compile(r",\s*([^,]+?)\s*$")


def performer_tail(masked_side: str, side: str, known: set[str]) -> tuple[str | None, int]:
    """(surname, offset of the performer within the side) for a side that is
    only a performer at its end; (None, 0) otherwise."""
    for pat in (PERFORMER_TAIL, COMMA_TAIL):
        m = pat.search(masked_side)
        if m and m.start(1) > 0:
            p = performer_name(side[m.start(1):], known)
            if p:
                return p, m.start(1)
    return None, 0


ORD_TAIL = re.compile(r"\s*\d+-[яйе][яй]?\s*$")
# Captions also print a bare figure: `Испанка (г-жа Павлова 2)`, `Эсмеральда—г-жа Ѳедорова 2`.
ORD_TAIL_BARE = re.compile(r"\s*\d+(?:-[яйе][яй]?)?\s*$")


def performer_name(side: str, known: set[str], bare_ord: bool = False) -> str | None:
    """The surname if this half of the pair is a performer, else None.

    A performer half is an optional honorific plus one or two name tokens whose
    last token is a known surname form. Requiring surname membership is what
    lets the role half be lowercase and unconstrained without the pattern
    drifting into ordinary prose. `bare_ord` (captions only) also strips a
    bare figure after the name.
    """
    t = (ORD_TAIL_BARE if bare_ord else ORD_TAIL).sub("", HON_ONLY.sub("", side.strip(" .,")))
    had_hon = bool(HON_ONLY.match(side.strip()))
    toks = [x for x in re.split(r"\s+", t) if x]
    if not toks or len(toks) > 3:
        return None
    last = key_of(toks[-1].strip(".,"))
    if last in known:
        return last
    # an honorific alone is good evidence even for a surname we do not hold
    if had_hon and len(toks) == 1 and re.match(r"[А-ЯЀ-ЏІѲѴ]", toks[0]):
        return last
    return None


def trim_leading_performers(role: str, known: set[str]) -> str:
    """Drop leading comma-separated segments that are just a surname.

    Cast lists separate pairs with commas as well as semicolons, so the role
    half of one pair can start inside the performer half of the last one:
    `Гельцеръ, Коленъ, молодой крестьянинъ, влюбленный въ Лизу` is really the
    role `Коленъ, …` with the previous pair's performer `Гельцеръ` stuck on the
    front. A segment is a performer if every word in it is a known surname form
    (plus an optional ordinal), which keeps genuine descriptive roles --
    `дона Серафина, племянница Мендоза` -- intact.
    """
    segs = [x.strip() for x in role.split(",")]
    while len(segs) > 1:
        # `и г. Тихомировъ` -- the previous pair's second performer, honorific
        # and all -- counts too (2026-10-22, once `г.` stopped cutting it off)
        seg0 = re.sub(r"^(?:[иа]\s+)?", "", segs[0])
        seg0 = HON_ONLY.sub("", seg0)
        words = [w for w in re.split(r"\s+|\bи\b", seg0) if w
                 and not re.fullmatch(r"\d+-[яй]", w)
                 and not re.fullmatch(r"[А-ЯЀ-ЏІѲѴ]\.", w)]
        if words and all(key_of(w.strip(".")) in known for w in words):
            segs.pop(0)
        else:
            break
    return ", ".join(segs).strip()


def plausible_role(role: str) -> bool:
    r = role.strip()
    if len(r) < 2 or NOT_A_ROLE.search(r) or ROLE_VERB.search(r):
        return False
    if ROLE_PROSE.match(r) or ROLE_FRAGMENT.match(r) or ROLE_ATTRIBUTION.search(r):
        return False
    # a bare honorific+surname on the left is a performer, not a role
    if HONORIFIC.match(r):
        return False
    # nor is a role with a performer inside it (`Дугминта, г. Гердтъ, солистъ
    # Его Величества`): two pairs run together, the role cannot be trusted
    return not re.search(r"(?:^|[\s,])(?:г\.г\.|гг?\.|г-жа|г-жи|г-нъ|г-жей|г-жою)\s*[А-ЯЀ-ЏІѲѴ]", r)

csv.field_size_limit(10_000_000)

MONTHS = {
    "январ": 1, "феврал": 2, "март": 3, "апрѣл": 4, "апрел": 4, "ма": 5,
    "іюн": 6, "июн": 6, "іюл": 7, "июл": 7, "август": 8, "сентябр": 9,
    "октябр": 10, "ноябр": 11, "декабр": 12,
}
DATE_RE = re.compile(
    r"(\d{1,2})-(?:го|ro)\s+("
    r"январ\w*|феврал\w*|март\w*|апрѣл\w*|апрел\w*|ма[яй]|мая|"
    r"іюн\w*|июн\w*|іюл\w*|июл\w*|август\w*|сентябр\w*|октябр\w*|"
    r"ноябр\w*|декабр\w*)", re.I)


def month_of(word: str) -> int | None:
    w = key_of(word)
    if w.startswith(("мая", "май")):
        return 5
    for stem, n in sorted(MONTHS.items(), key=lambda x: -len(x[0])):
        if w.startswith(stem):
            return n
    return None


def season_years(season: str) -> tuple[int, int] | None:
    """'1901-02' -> (1901, 1902). Also tolerates '1901-1902'."""
    m = re.match(r"^(\d{4})-(\d{2,4})$", season.strip())
    if not m:
        return None
    y1 = int(m.group(1))
    tail = m.group(2)
    y2 = int(tail) if len(tail) == 4 else (y1 // 100) * 100 + int(tail)
    if y2 < y1:
        y2 += 100
    return y1, y2


# Julian month lengths. Imperial Russia used the Julian calendar until 1918 and
# this project stores dates as printed, so February has 29 days in EVERY year
# divisible by 4 -- including 1900, which the Gregorian calendar skips.
# `research.event` already holds 6 real events on 1900-02-29, and that is also
# why `date_undate` is VARCHAR there rather than DATE.
_DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)


def julian_days_in_month(year: int, month: int) -> int:
    if month == 2 and year % 4 == 0:
        return 29
    return _DAYS[month - 1]


def resolve_date(day: int, month: int, season: str) -> str | None:
    """A theatrical season runs late Aug - May, so the month picks the year.

    Returns a plain string, never a `datetime.date`: `datetime` applies
    Gregorian rules and rejects 29 February 1900, a date this corpus genuinely
    contains. An earlier version used `datetime.date(...).isoformat()` inside a
    try/except and so dropped those silently.
    """
    yy = season_years(season)
    if not yy or not (1 <= month <= 12):
        return None
    # August belongs to the season's FIRST year: every season opens in late
    # August (16-31 Aug in the Repertoire, 1890-91..1910-11) and ends by late May,
    # so no performance falls in the second year's summer. With `>= 9` the
    # 1906-07 Moscow review's «30-го августа» opening became 1907-08-30
    # (2026-10-30, RG: "Yes, fix them").
    year = yy[0] if month >= 8 else yy[1]
    if not (1 <= day <= julian_days_in_month(year, month)):
        return None
    return f"{year:04d}-{month:02d}-{day:02d}"


# A date printed WITH a year before the season belongs to an older staging:
# `Балетъ «Жизель» былъ въ Москвѣ исполненъ впервые 15-го сентября 1844 года`
# in the 1893-94 review is 1844-09-15, not 1893-09-15 (RG 2026-10-26, option A:
# "apply A to the 99 rows"). Only an EARLIER year counts: a later one is a
# print slip (1901-02 SP f. 189 prints «2-го января 1903 года» for 1902; a
# reader pencilled the 2 into the scanned copy), so the season rule stands.
YEAR_AFTER = re.compile(r"\s*(1[5-9]\d\d)(?!\d)")
# The same year printed just BEFORE the date: «въ 1860 году 12-го апрѣля», «Въ 1818 году, 20-го сентября»,
# «въ 1887 г.—26 января» (review-date sweep, RG 2026-11-30: "Yes, test and apply"; the 1904-05 «Голубая Георгина»
# credit was dated 1905-04-12 for 1860).
YEAR_BEFORE = re.compile(r"(?<!\d)(1[5-9]\d\d)\s*(?:г\.|года|году|годъ)?\s*[,—–-]?\s*\(?\s*$")


def dates_in(body: str, season: str) -> list[tuple[int, int, int | None, str | None]]:
    """(offset, day, month, ISO date or None) for each printed day-month date."""
    yy = season_years(season)
    out = []
    for m in DATE_RE.finditer(body):
        day, month = int(m.group(1)), month_of(m.group(2))
        iso = None
        if month:
            y = YEAR_AFTER.match(body, m.end()) or YEAR_BEFORE.search(body, max(0, m.start() - 20), m.start())
            if y and yy and int(y.group(1)) < yy[0]:
                year = int(y.group(1))
                if 1 <= day <= julian_days_in_month(year, month):
                    iso = f"{year:04d}-{month:02d}-{day:02d}"
            else:
                iso = resolve_date(day, month, season)
        out.append((m.start(), day, month, iso))
    return out


def load_credits(con) -> tuple[dict, dict]:
    """(person_id, folded role) and (person_id, folded work) -> seasons credited."""
    rows = con.execute("""
        SELECT pl.person_id, c.label, c.role_name, sp.season
        FROM raw.person_entry_credit c
        JOIN raw.person_entry pe ON pe.entry_id = c.entry_id
        JOIN entities.person_link pl ON pl.entry_id = pe.entry_id
        JOIN raw.source_pages sp ON sp.page_id = pe.page_id
        WHERE c.role_name IS NOT NULL AND c.role_name <> ''
    """).fetchall()
    by_role: dict[tuple[str, str], set[str]] = collections.defaultdict(set)
    by_work: dict[tuple[str, str], set[str]] = collections.defaultdict(set)
    for pid, work, role, season in rows:
        pid = str(pid)
        if role:
            by_role[(pid, key_of(role))].add(season or "")
        if work:
            by_work[(pid, key_of(work))].add(season or "")
    return by_role, by_work


# A review's FIRST page often opens with the tail of the previous section,
# because an issue packs two reviews onto one printed page -- 1912-13 SP opens
# with the last paragraphs of the opera review. build_bilingual already drops
# those for reading; the assertion builder has to as well, or it mines them.
# It did: the only "assertion" the 1912-13 ballet review produced was
# `представленій, посвященныхъ отечественнымъ авторамъ, и 16 %` -- `Вагнеру`,
# parsed out of an opera statistics sentence.
SECTION_HEADING = {"балетъ", "опера", "драма"}


def block_continuations(con) -> dict[str, str]:
    """entities.review_block_continuation (build_reviews_duckdb): block_id -> the rest of the word it breaks off."""
    if not con.execute("""SELECT 1 FROM information_schema.tables WHERE table_schema = 'entities'
            AND table_name = 'review_block_continuation'""").fetchone():
        return {}
    return dict(con.execute("SELECT block_id, continuation FROM entities.review_block_continuation").fetchall())


# A cast or dance list that runs on past the foot of a page or a picture (#168, 2026-12-24): `Комета— | г-жа
# Самойлова; Марсъ—…`, `Сатиры — | гг. Ширяевъ, Горскій;`, `Pas — г-жи Парфентьева, Трефилова, | Васильева,
# Борхардтъ…;`. The block that breaks off open reads on, for READING only, to the end of the list item in the next
# text block (its first `;` or sentence-ending period), and the person mentions there are read with it; the next
# block then leaves them out, so no name is read twice. Open = it ends on a dash (with or without an honorific),
# on a bare honorific, or on `,` / ` и` inside a list that has an honorific or a dash in its current clause. Nothing
# is joined when the head names no person, or reaches a dash or a colon first: `Ермолова, | цыганъ—г. Домашевъ` begins a new
# item, and `Б и В — Pas de trois` belongs to the dance after the break.
RUN_ON_ROLE = re.compile(r"[—–]\s*(?:г-ж[аиѣ]|г-нъ|гг?\.)?\s*$|(?:^|\s)(?:г-ж[аиѣ]|г-нъ|гг?\.)\s*$")
YEAR_G = re.compile(r"\d\s*гг?\.\s*$")   # `Въ 1857 г.` is a year, not an honorific
RUN_ON_LIST = re.compile(r"(?:,|\s[иИ])\s*$")
LIST_CLAUSE = re.compile(r"(?:г-ж[аиі]|г-нъ|г\.г\.|гг\.|г\.|восп|в-ц|в-к|[—–])")
RUN_ON_STOP = re.compile(r";|\.(?=\s|$)|[—–:]|\n\s*\n")


def run_on(a_body: str, b_text: str, cont: str) -> tuple[int, int] | None:
    """(start, end) of the head of the next block's reflowed text that completes the list item `a_body` breaks off,
    or None. With a word already joined (`cont`), the head starts after that word."""
    b = reflow(b_text)
    start = len(cont) if cont else 0
    if cont:
        nxt = b[start:].lstrip()
        if not (nxt.startswith(",") or re.match(r"[иИ]\s", nxt)):
            return None
        clause = re.split(r"[;]|\.(?=\s)", mask_periods(a_body))[-1]
        if not LIST_CLAUSE.search(clause):
            return None
    else:
        tail = a_body.rstrip()
        if YEAR_G.search(tail):
            return None
        if not RUN_ON_ROLE.search(tail):
            if not RUN_ON_LIST.search(tail):
                return None
            clause = re.split(r"[;]|\.(?=\s)", mask_periods(tail))[-1]
            if not LIST_CLAUSE.search(clause):
                return None
    stop = RUN_ON_STOP.search(mask_periods(b), start)
    if stop and stop.group(0) in "—–:":
        return None
    end = stop.start() if stop else len(b)
    if end - start > 600 or not b[start:end].strip(" ,"):
        return None
    return start, end


def first_page_skip(blocks: list[tuple]) -> int:
    """`block_index` of the review's own section heading on its first page.

    Returns the stored block_index, NOT the position in this list: block_index
    is 1-based in the CSV, so comparing a list position against it silently
    skips one block too few and let the 1912-13 opera tail through.
    """
    for b in blocks:
        if b[3] != "heading":
            continue
        if (b[4] or "").strip().strip(".").strip().lower() in SECTION_HEADING:
            return int(b[2])
    return 0



# --- dancers the mention matcher left tied (RG 2026-10-26) -------------------
# The matcher ranks a surname's candidates on general evidence and leaves a
# tie unlinked. For a dancer in a numbered dance three narrower facts settle
# many of them, tried in this order and recorded in link_method:
#   A  only one candidate fits the gender (surname ending, else the list's
#      honorific), the number printed on or right after the name (`2-я`,
#      `Егорова 2`, which the name reader leaves outside the surface) -- the
#      person must be printed with that number that season, in any list --
#      and a printed first initial (`М. Петипа`);
#   A2 of those, only one is not already named elsewhere in the same list
#      (`Новикова 2-я, … Новикова`: the bare one is the other Новикова);
#   B  only one of those stood in that city's BalletArtists list that season;
#   C  only one of them (in the company, if any are) is credited in the
#      dance's own ballet that season in the company lists.
# Anything still tied stays unlinked with its candidates listed. Pupils
# (воспитанницы) are not in the company lists, so B never picks for them.
TIE_HON = re.compile(r"(г-жа|г-жи|г-нъ|г\.г\.|гг\.|г\.|в-цы|в-ца|в-ки|в-къ|"
                     r"воспитанниц\w*|воспитанник\w*)")


def _k4(t: str) -> str:
    return " ".join(w[:4] for w in re.findall(r"[а-яёѣіѳa-z]+", (t or "").lower()))


def resolve_dancer_ties(con, dances: list[dict]) -> collections.Counter:
    # the matcher's own lexicon, so the candidates are the ones it tied
    # (its stored candidate_ids stop at 8)
    lex = build_lexicon(Path(""), con)
    index = lex.person
    gender = {pid: meta.get("gender") for pid, meta in lex.person_meta.items()}
    company: dict[tuple, set] = collections.defaultdict(set)
    ords: dict[tuple, set] = collections.defaultdict(set)
    for pid, season, city, fam in con.execute("""
            SELECT pl.person_id::VARCHAR, s.season, s.city, pe.family_name
            FROM raw.person_entry pe JOIN entities.person_link pl USING (entry_id)
            JOIN raw.source_pages s ON s.page_id = pe.page_id
            WHERE pe.entity_type = 'BalletArtists'""").fetchall():
        company[(pid, season)].add(city)
        for m in re.finditer(r"(\d+)\s*-\s*[ейяй]", fam or ""):
            ords[(pid, season)].add(m.group(1))
    for key, nums in lex.ordinal_by_season.items():
        ords[key] |= nums
    first_initial = {pid: ((meta.get("display") or "").partition(",")[2].split() or [""])[0][:1]
                     for pid, meta in lex.person_meta.items()}
    credits: dict[tuple, set] = collections.defaultdict(set)
    for pid, season, label in con.execute("""
            SELECT pl.person_id::VARCHAR, s.season, pc.label
            FROM raw.person_entry_credit pc JOIN raw.person_entry pe USING (entry_id)
            JOIN entities.person_link pl USING (entry_id)
            JOIN raw.source_pages s ON s.page_id = pe.page_id
            WHERE pc.credit_type = 'named_work'""").fetchall():
        credits[(pid, season)].add(_k4(label))
    titles = {w: t for w, t in con.execute(
        "SELECT work_id::VARCHAR, canonical_title FROM research.work").fetchall()}
    stat: collections.Counter = collections.Counter()
    for x in dances:
        season, city, pt = x["season"], x["city"], x["printed_text"] or ""
        wt = _k4(titles.get(x["work_id"] or "", ""))
        named_here = {dn["entity"] for dn in x["dancers"] if dn["entity"]}
        for dn in x["dancers"]:
            if x.get("historical"):
                # a quoted cast from an earlier year: no tie is settled by the review's season
                dn["entity"], dn["method"] = "", "historical passage"
                continue
            if dn["entity"]:
                dn["method"] = "mention"
                continue
            dn["method"] = ""
            surf = dn["surface"]
            base = re.sub(r"\s*\d+\s*-?\s*[ейяй]?\b", "", surf).strip()
            base = re.sub(r"^([А-ЯЁѲІ]\.\s*)+", "", base).strip()
            cands = list(dict.fromkeys(index.get(key_of(base), [])
                         or [c for c in (dn["cand_ids"] or "").split("|") if c]))
            if len(cands) < 2:
                continue
            lead, after = dn.get("lead", ""), dn.get("after", "")
            hon = TIE_HON.findall(lead)
            g = canon_gender(base) or surface_gender(base, hon[-1] if hon else "")
            if g:
                cands = [c for c in cands if (gender.get(c) or g) == g]
            m = (re.search(r"(\d+)\s*-?\s*[ейяй]?\b", surf)
                 or re.match(r"\s*(\d)(?:\s*-?\s*[ейяй]+)?(?!\d)", after))
            if m:
                cands = [c for c in cands if m.group(1) in ords.get((c, season), set())]
            ini = re.search(r"((?:[А-ЯЁѲІ]\.\s*){1,2})$", lead[-10:])
            if ini:
                fit = [c for c in cands if first_initial.get(c) == ini.group(1)[0]]
                if fit:
                    cands = fit
            excl = [c for c in cands if c not in named_here]
            inco = [c for c in excl if city in company.get((c, season), set())]
            cred = [c for c in (inco or excl)
                    if wt and any(wt in lab for lab in credits.get((c, season), ()))]
            if len(cands) == 1:
                dn["entity"], dn["method"] = cands[0], "tie: gender/number/initial"
            elif len(excl) == 1:
                dn["entity"], dn["method"] = excl[0], "tie: other one already in this list"
            elif len(inco) == 1:
                dn["entity"], dn["method"] = inco[0], "tie: company that season"
            elif len(cred) == 1:
                dn["entity"], dn["method"] = cred[0], "tie: credited in this ballet"
            if dn["method"]:
                stat[dn["method"]] += 1
                named_here.add(dn["entity"])
    return stat


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reviews-dir", required=True, type=Path)
    ap.add_argument("--db", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--genre", default="Ballet")
    a = ap.parse_args()

    con = duckdb.connect(str(a.db))
    by_role, by_work = load_credits(con)
    print(f"spiski credits indexed: {len(by_role):,} (person, role) pairs, "
          f"{len(by_work):,} (person, work) pairs")

    person_family, person_g = {}, {}
    for pid, fam, disp in con.execute(
            "SELECT person_id, canonical_family_name, display_name FROM research.person").fetchall():
        person_family[str(pid)] = fam or ""
        person_g[str(pid)] = person_gender(disp or "", fam or "")
    known_surnames: set[str] = set()
    for fam in set(person_family.values()):
        if fam:
            known_surnames |= surname_forms(fam)

    pages = {r[0]: {"season": r[1], "city": r[2], "genre": r[3], "folio": r[4]}
             for r in con.execute("""SELECT page_id, season, city, genre,
                                     printed_folio FROM raw.review_page""").fetchall()}
    blocks = con.execute("""
        SELECT block_id, page_id, block_index, block_type, text, caption_text
        FROM raw.review_block ORDER BY page_id, block_index""").fetchall()
    mentions = collections.defaultdict(list)
    for r in con.execute("""
            SELECT block_id, mention_type, char_start, char_end, surface,
                   entity_id, candidates_n, candidate_ids
            FROM entities.review_mention ORDER BY block_id, char_start""").fetchall():
        mentions[r[0]].append(r)

    # Work mentions earlier on the same page, in reading order. A cast list in a
    # paragraph often names no title because the title was given a block or two
    # above. Inheriting is only safe when the page has settled on ONE work so
    # far: measured over the gap, 255 assertions have exactly one resolved work
    # earlier on their page, 464 have none at all, and 111 have two or more --
    # so this recovers the first group and declines the rest rather than
    # attaching a cast to the wrong ballet. Provenance is recorded in
    # `work_source` either way.
    # Works that never govern a cast statement (2026-10-26): a review-only work
    # that is not a ballet -- Schumann's «Карнавалъ» named as the source of
    # Фокинъ's ballet, Tchaikovsky's cantata -- since the cast on the stage
    # belongs to a ballet, not to them.
    non_governing = {str(w) for (w,) in con.execute("""
        SELECT work_id FROM research.work
        WHERE coalesce(work_source, 'repertoire') = 'review'
          AND coalesce(canonical_genre, '') NOT ILIKE '%бал%'""").fetchall()}
    page_works: dict[str, list[tuple[int, str, str]]] = collections.defaultdict(list)
    for page_id, bidx, surface, eid in con.execute("""
            SELECT m.page_id, b.block_index, m.surface, m.entity_id
            FROM entities.review_mention m
            JOIN raw.review_block b ON b.block_id = m.block_id
            WHERE m.mention_type = 'work' AND m.entity_id IS NOT NULL
            ORDER BY m.page_id, b.block_index, m.char_start""").fetchall():
        if str(eid) in non_governing:
            continue
        page_works[page_id].append((bidx, surface, str(eid)))
    # the previous page of the same review, for the carry-over in govern()
    _pages_sorted = sorted({b[1] for b in blocks})
    prev_page = {b: a for a, b in zip(_pages_sorted, _pages_sorted[1:])
                 if a.rsplit("_p", 1)[0] == b.rsplit("_p", 1)[0]}

    # Quoted dance names from the 2026-10-26 worklist, with the ballet it found
    # for each (docs/eval/review_dance_named.csv): block, surface, occurrence.
    named_dance: dict[tuple[str, str, int], tuple[str, str]] = {}
    nd_path = Path("docs/eval/review_dance_named.csv")
    if nd_path.exists():
        for r in csv.DictReader(open(nd_path, encoding="utf-8")):
            named_dance[(r["block_id"], r["surface"], int(r["occurrence"]))] = (
                r["parent_work_id"], r["parent_title"])
    # Caption pairings ruled by RG (docs/eval/review_caption_pairings.csv): a caption that names roles and people
    # without saying who is who (`Эсмеральда съ матерью (г-жи Другашева и Ѳедорова 2)`) is paired from the review's
    # own cast list. One row per statement: block, role, the person mention's surface in the caption. Every row
    # must produce its statement.
    caption_pairings: dict[str, list[dict]] = collections.defaultdict(list)
    cp_path = Path("docs/eval/review_caption_pairings.csv")
    if cp_path.exists():
        for r in csv.DictReader(open(cp_path, encoding="utf-8")):
            caption_pairings[r["block_id"]].append(r)
    cp_done: set[tuple[str, str]] = set()
    dances: list[dict] = []
    # Blocks quoting an earlier year's cast (docs/eval/review_historical_passages.csv, read again below for the
    # dates): their performers are not resolved through the spiski credits, which are the review season's (RG
    # 2026-11-03: the 1865 «Путешествующая танцовщица» cast had linked «г-жа М. С. Петипа» to Петипа 1-я that way).
    _hp = Path("docs/eval/review_historical_passages.csv")
    # scope 'part' rows only record a block that is partly a quoted old cast (RG 2026-11-07, so every historical block can be
    # found again); its old rows are dated in review_assertion_overrides.csv and its names unlinked in review_mention_links.csv.
    historical_blocks = ({r["block_id"] for r in csv.DictReader(open(_hp, encoding="utf-8")) if r.get("scope", "whole") != "part"}
                         if _hp.exists() else set())

    # people the corpus knows as composers or musicians (see the composer pass)
    composer_ok = {str(r[0]) for r in con.execute("""
        SELECT person_id FROM research.production_credit
        WHERE role_category IN ('music', 'instrumentation') AND person_id IS NOT NULL
        UNION SELECT pl.person_id FROM raw.person_entry pe
        JOIN entities.person_link pl USING (entry_id) WHERE pe.entity_type = 'Musicians'
    """).fetchall()}

    out: list[dict] = []
    solos: list[dict] = []
    n_pairs = resolved_by_credit = already = unresolved = 0
    # the first block index to trust on each review's opening page
    first_page: dict[tuple, str] = {}
    for bid, pid, bidx, bt, tx, cap in blocks:
        pg = pages.get(pid)
        if not pg:
            continue
        key = (pg["season"], pg["city"], pg["genre"])
        if key not in first_page or pid < first_page[key]:
            first_page[key] = pid
    skip_before: dict[str, int] = {}
    by_page: dict[str, list[tuple]] = collections.defaultdict(list)
    for row in blocks:
        by_page[row[1]].append(row)
    for pid in set(first_page.values()):
        skip_before[pid] = first_page_skip(by_page[pid])

    inherited = skipped_foreign = 0
    conts = block_continuations(con)
    # lists that run on into the next text block (run_on above)
    text_of = {b[0]: b[4] for b in blocks}
    borrowed: dict[str, tuple[str, list]] = {}
    hidden: dict[str, set[int]] = collections.defaultdict(set)
    n_runon = 0
    for a_id, b_id in next_text_blocks(a.reviews_dir).items():
        if not text_of.get(a_id) or not text_of.get(b_id):
            continue
        cont = conts.get(a_id, "")
        a_body = reading_text(text_of[a_id], cont)
        span = run_on(a_body, text_of[b_id], cont)
        if not span:
            continue
        st, en = span
        b_flow = reflow(text_of[b_id])
        append = ("" if cont else " ") + b_flow[st:en].rstrip()
        shift = len(a_body) - st + (0 if cont else 1)
        got = [m for m in mentions.get(b_id, []) if m[1] == "person" and m[2] >= st and m[3] <= en]
        if not got:
            continue   # no name in the head (`Шаджа—г-нъ | groise)`, a reading-order slip): nothing to read on for
        borrowed[a_id] = (append, [(m[0], m[1], m[2] + shift, m[3] + shift) + tuple(m[4:]) for m in got])
        hidden[b_id] |= {m[2] for m in got}
        n_runon += 1
    print(f"lists run on into the next block: {n_runon:,} joins, "
          f"{sum(len(v[1]) for v in borrowed.values()):,} names read with the block before")
    for block_id, page_id, _bidx, _btype, text, caption in blocks:
        if _bidx < skip_before.get(page_id, 0):
            skipped_foreign += 1
            continue
        page = pages.get(page_id)
        if not page or (a.genre and page["genre"] != a.genre):
            continue
        body = reading_text(text, conts.get(block_id, "")) if text else reflow(caption or "")
        if not body:
            continue
        ms = [m for m in mentions.get(block_id, [])
              if not (m[1] == "person" and m[2] in hidden.get(block_id, ()))]
        if text and block_id in borrowed:
            body += borrowed[block_id][0]
            ms = ms + borrowed[block_id][1]
        works_here = [m for m in ms if m[1] == "work" and str(m[5] or "") not in non_governing]

        def govern(at: int) -> tuple[str, str, str, bool]:
            """Governing work at offset `at`, one rule for cast statements,
            solos and dance numbers: the nearest work named before it in the
            block (else the block's first); else the one work the page has
            named so far; else, when the page names NO work at all, the last
            work of the previous page of the same review (`previous-page`,
            RG 2026-10-26: cast and dance lists run over a page break with no
            title on the continuation page -- 55 of 62 such carry-overs agree
            with the spiski). Two or more works earlier on the page: none."""
            prior = [w for w in works_here if w[3] <= at]
            wm = prior[-1] if prior else (works_here[0] if works_here else None)
            w_surface = wm[4] if wm else ""
            w_id = (wm[5] or "") if wm else ""
            w_source = "block" if wm else ""
            inh = False
            if not w_id:
                earlier = [w for w in page_works.get(page_id, []) if w[0] < _bidx]
                distinct = {w[2] for w in earlier}
                if len(distinct) == 1:
                    w_id = earlier[-1][2]
                    w_source = "page-earlier-block"
                    if not w_surface:
                        w_surface = earlier[-1][1]
                    inh = True
                elif len(distinct) > 1:
                    w_source = w_source or "ambiguous-on-page"
                elif (not page_works.get(page_id)
                      and page_works.get(prev_page.get(page_id, ""))):
                    pw = page_works[prev_page[page_id]][-1]
                    w_id, w_source, inh = pw[2], "previous-page", True
                    if not w_surface:
                        w_surface = pw[1]
            return w_surface, w_id, w_source, inh
        def caption_work(a: int, b: int):
            """CAPTIONS: the ballet a caption names (`(«Синяя борода», балетъ …)`, or its head line)
            governs its whole cast: the first linked work mention outside the statement's own span
            [a, b) (a role word can be a title too: «Эсмеральда—г-жа Ѳедорова 2» under «Дочь Гудулы»)."""
            for w in works_here:
                if w[5] and not (a <= w[2] < b):
                    return w[4], str(w[5]), "caption"
            return None

        # a date stated in this block governs the pairs that follow it
        dates = dates_in(body, page["season"])

        def work_and_date(at: int) -> tuple[str, str, str, str, bool]:
            """Governing work and date for a statement at offset `at`.

            The same rules as the cast pairs below: nearest work mention before
            it in the block, else the one work the page has settled on so far;
            nearest date before it in the block. The last value says whether
            the work was inherited from an earlier block.
            """
            w_surface, w_id, w_source, inh = govern(at)
            pd = [d for d in dates if d[0] <= at] or dates
            iso_d = pd[-1][3] if pd else None
            return w_surface, w_id, w_source, iso_d or "", inh

        last_solo_end = -1
        for sm in SOLO.finditer(body):
            # the comma form (no `на`) only continues a list already started:
            # it must follow a solo clause directly, or `, Колокольчикъ—г-жа
            # Рославлева` -- a role in «Папоротникъ» -- reads as a bell solo
            if not body[sm.start():sm.start(1)].strip():
                if body[last_solo_end:sm.start()].strip(" ") not in (",", ";"):
                    continue
            p_a = sm.end()
            p_b = solo_span_end(body, p_a)
            last_solo_end = p_b
            # one row per player: split `гг. Гордонъ и Беме` / `г. Кюне-Вальтеръ,
            # Вагнеръ и г. Инспрукеръ` on `,` and `и`, and take the name
            # mention inside each piece -- a piece with none (an unknown
            # surname, `г. Омъ`) still makes a row, unresolved. A piece that is
            # only a title (`солистъ Его Величества`) is not a player.
            pieces, pos = [], p_a
            for sep in list(re.finditer(r",\s*|\s+и\s+", body[p_a:p_b])) + [None]:
                end = p_a + sep.start() if sep else p_b
                if body[pos:end].strip(" ,.;"):
                    pieces.append((pos, end))
                pos = p_a + sep.end() if sep else p_b
            w_surface, w_id, w_source, iso_d, _ = work_and_date(sm.start())
            rows_here = []
            for c_a, c_b in pieces:
                hit = [m for m in ms if m[1] == "person" and c_a <= m[2] < c_b]
                if hit:
                    rows_here += [(m, "") for m in hit]
                elif not re.match(r"\s*(солистъ|артистъ)\b", body[c_a:c_b]):
                    rows_here.append((None, body[c_a:c_b].strip(" ,.;")))
            for m, txt in rows_here:
                solos.append({
                    "page_id": page_id, "block_id": block_id,
                    "season": page["season"], "city": page["city"],
                    "printed_folio": page["folio"] or "",
                    "date_undate": iso_d,
                    # verbatim, `на` included only where printed
                    "instrument_surface": body[sm.start():sm.end(1)].strip(),
                    "performer_surface": m[4] if m else txt,
                    "printed_text": body[sm.start():p_b].strip(" ,;"),
                    "performer_person_id": (m[5] or "") if m else "",
                    "performer_candidates_n": m[6] if m else "",
                    "performer_candidate_ids": (m[7] or "") if m else "",
                    "link_method": ("already-linked" if m and m[5]
                                    else "unresolved"),
                    "work_surface": w_surface, "work_id": w_id,
                    "work_source": w_source,
                })

        masked_body = mask_periods(body)
        is_caption = bool(caption) and not text
        pair_iter = [(pm, False) for pm in (PAIR_CAPTION if is_caption else PAIR).finditer(masked_body)]
        if is_caption:
            pair_iter += [(pm, True) for pm in CAPTION_ROLE_PAREN.finditer(masked_body)
                          if not PAREN_MANY.search(pm.group(2))]
        taken: set[int] = set()   # person mentions already read as a performer in this block
        for pm, is_paren in pair_iter:
            # spans come from the masked text, strings from the real one
            left, right = body[pm.start(1):pm.end(1)], body[pm.start(2):pm.end(2)]
            left_p = performer_name(left, known_surnames, bare_ord=is_caption)
            right_p = performer_name(right, known_surnames, bare_ord=is_caption)
            if is_caption and left_p and right_p:
                # Both halves look like names because a role word is also a surname the corpus
                # holds (`Принцъ Дезире—г. Мордкинъ`, `Г-нъ Камарго (г. Аистовъ)`). In a caption
                # the bracket holds the performer; otherwise the half with the honorific does.
                lh, rh = bool(HON_ONLY.match(left.strip())), bool(HON_ONLY.match(right.strip()))
                if is_paren or (rh and not lh):
                    left_p = None
                elif lh and not rh:
                    right_p = None
            l_off = r_off = 0
            if not left_p and not right_p:
                left_p, l_off = performer_tail(pm.group(1), left, known_surnames)
                if not left_p:
                    right_p, r_off = performer_tail(pm.group(2), right, known_surnames)
            # exactly one side must be a performer, or we cannot tell which is
            # the role -- `Гельцеръ — Манохинъ` is skipped rather than guessed
            if bool(left_p) == bool(right_p):
                continue
            if right_p:
                role_raw, perf_a, perf_b = left, pm.start(2) + r_off, pm.end(2)
                grammar = "role-performer"
            else:
                role_raw, perf_a, perf_b = right, pm.start(1) + l_off, pm.end(1)
                grammar = "performer-role"
            if is_paren:
                if not right_p:
                    continue
                grammar = "role-paren"
            perf_side = right if right_p else left
            if CRAFT_SIDE.search(perf_side) or CRAFT_SIDE.search(body[max(0, perf_a - 40):perf_a].split("—")[-1].split("–")[-1]):
                continue
            role_s = trim_leading_performers(
                role_raw.strip(" .,;:«»„“"), known_surnames)
            # `Г-жа Мравина—въ роли Розины`: the commonest caption form (127 ballet captions, none
            # read before 2026-11-30, because ROLE_PROSE rejects a role opening «въ роли»). With a
            # performer on the other side of the dash, «въ роли X» is the role X. Singular only:
            # `въ роляхъ Флоры и Купидона` pairs two roles with two people and is read elsewhere.
            if grammar == "performer-role":
                vr = V_ROLI.match(role_s)
                if vr:
                    role_s, grammar = vr.group(1).strip(" .,;:«»„“"), "performer-v-roli"
                elif is_caption and re.match(r"въ(?:\s|$)", role_s) and not re.match(r"въ\s+роляхъ\s", role_s):
                    # `Г-жа Гельцеръ — въ «Pas classique hongrois»`, `—въ танцѣ «Polka»`: a dance named in
                    # quotes, which the caption pair cuts at «; not a role. (`въ роляхъ X` is left as before.)
                    continue
            # `Г-нъ Камарго (г. Аистовъ)`: in a bracket caption the left half is the role even
            # when it opens with an honorific (the character is «Monsieur Camargo»)
            if not (plausible_role(role_s)
                    or (is_paren and plausible_role(HON_ONLY.sub("", role_s)))):
                continue
            # the person mention overlapping the performer half of the pair
            person = next((m for m in ms if m[1] == "person"
                           and not (m[3] <= perf_a or m[2] >= perf_b)), None)
            if not person:
                continue
            n_pairs += 1
            taken.add(person[2])
            cands = [c for c in (person[7] or "").split("|") if c]
            entity = person[5] or ""
            method = "already-linked" if entity else ""

            # governing work: nearest work mention before this pair
            work_surface, work_id, work_source, _inh = govern(perf_a)
            if is_caption:
                cw = caption_work(pm.start(1), pm.end(2))
                if cw:
                    work_surface, work_id, work_source = cw
            if _inh:
                inherited += 1

            # --- the credit join ---
            # Gender still constrains it. Without this the join resolved
            # `г-жа Смирнова` to `Смирновъ, Александръ Митрофановичъ`: the
            # credit table is keyed by person, so a same-surname relative of the
            # other gender is a perfectly good index hit and a wrong answer.
            hon = HONORIFIC.match(body[perf_a:perf_b])
            want_g = surface_gender(body[perf_a:perf_b],
                                    hon.group(1) if hon else "")

            def gender_ok(pid: str) -> bool:
                if not want_g:
                    return True
                g = person_g.get(pid)   # patronymic first (#159: 2835 Легатъ)
                return (g is None) or (g == want_g)

            rk = key_of(role_s)
            if not entity and cands and block_id not in historical_blocks:
                cands = [c for c in cands if gender_ok(c)]
                hits = [c for c in cands if (c, rk) in by_role]
                exact = [c for c in hits if page["season"] in by_role[(c, rk)]]
                pick = exact if len(exact) == 1 else (hits if len(hits) == 1 else [])
                if pick:
                    entity = pick[0]
                    method = ("spiski-credit-role-season" if len(exact) == 1
                              else "spiski-credit-role")
                    resolved_by_credit += 1
                elif work_surface:
                    wk = key_of(work_surface)
                    whits = [c for c in cands if (c, wk) in by_work]
                    if len(whits) == 1:
                        entity, method = whits[0], "spiski-credit-work"
                        resolved_by_credit += 1
            if entity and method == "already-linked":
                already += 1
            elif not entity:
                unresolved += 1

            prior_d = [d for d in dates if d[0] <= perf_a] or dates
            iso = prior_d[-1][3] if prior_d else None

            out.append({
                "page_id": page_id, "block_id": block_id,
                "season": page["season"], "city": page["city"],
                "printed_folio": page["folio"] or "",
                "date_undate": iso or "",
                "role_surface": role_s,
                # the separator a list leaves in front (`, г. Гердтъ`, `и г. …`)
                # is not part of the name
                "performer_surface": re.sub(r"^(?:[,;]\s*)?(?:[иа]\s+)?", "",
                                            body[perf_a:perf_b].strip()),
                "performer_person_id": entity,
                "performer_candidates_n": person[6],
                "performer_candidate_ids": person[7] or "",
                "link_method": method or "unresolved",
                "grammar": grammar,
                "work_surface": work_surface, "work_id": work_id,
                "work_source": work_source,
                # a solo the pair grammar happened to catch: numbered with the
                # cast rows (so no other assertion_id moves) but left out of
                # review_assertion -- SOLO reads it into review_solo instead
                "statement_kind": ("instrument solo" if SOLO_ROLE.match(role_s)
                                   else "dance" if is_dance_role(role_s)
                                   else "cast"),
            })
            if out[-1]["statement_kind"] == "dance":
                masked = mask_periods(body)
                # the whole name side of the dash, not just the performer half
                # the pair reader kept: `—г-жа Рославлева или г-жа Джури`,
                # `Собещанская, Германь и г. Ермоловъ 4-й,—Pas de cinq`
                if grammar == "role-paren":
                    # the dancers are exactly the bracket
                    names_a, names_b = pm.start(2), pm.end(2)
                    role_a, end = pm.start(1), pm.end(0)
                elif grammar == "role-performer":
                    names_a = pm.start(2)
                    stop = DANCE_STOP.search(masked, names_a)
                    end = stop.start() if stop else len(body)
                    role_a, names_b = pm.start(1), end
                else:
                    names_a, names_b = pm.start(1), pm.end(1)
                    role_a, end = pm.start(1), pm.end(2)
                dancers = []
                for m in ms:
                    if m[1] != "person" or m[2] < names_a or m[3] > names_b:
                        continue
                    if DANCE_CREATOR_CUE.search(body[max(names_a, m[2] - 30):m[2]]):
                        continue
                    seg = body[names_a:m[2]]
                    alt = seg.rfind("(") > seg.rfind(")")
                    dancers.append({"surface": m[4], "entity": m[5] or "",
                                    "cand_n": m[6], "cand_ids": m[7] or "",
                                    "alternate": alt,
                                    "lead": body[role_a:m[2]],
                                    "after": body[m[3]:m[3] + 8]})
                dances.append({
                    "page_id": page_id, "block_id": block_id,
                    "season": page["season"], "city": page["city"],
                    "printed_folio": page["folio"] or "", "date_undate": iso or "",
                    "dance_surface": role_s,
                    "printed_text": body[role_a:end].strip(" ,;."),
                    "source": "cast list", "span": (role_a, end),
                    "work_surface": work_surface, "work_id": work_id,
                    "work_source": work_source, "dancers": dancers,
                })

        # Further caption forms (2026-12-10; see CAPTION_GROUP and the patterns after it).
        if is_caption:
            def people_in(a: int, b: int) -> list:
                return [m for m in ms if m[1] == "person" and m[2] >= a and m[3] <= b]

            def add_cast(role_s: str, person, grammar: str, span: tuple = (0, 0)) -> None:
                """One cast statement from a caption form below, linked as the pair loop links."""
                role_s = role_s.strip(" .,;:«»„“")
                if not plausible_role(role_s):
                    return
                if person[2] in taken:
                    return
                taken.add(person[2])
                perf_a, perf_b = person[2], person[3]
                head = body[max(0, perf_a - 6):perf_a]
                hm = re.search(r"(г-жа|г-жи|г-нъ|гг?\.|Г-жа|Г-жи|Г-нъ|Гг?\.)\s*$", head)
                want_g = surface_gender(body[perf_a:perf_b], hm.group(1).lower() if hm else "")
                entity = person[5] or ""
                method = "already-linked" if entity else ""
                cands = [c for c in (person[7] or "").split("|") if c]
                w_surface, w_id, w_source, _inh = govern(perf_a)
                cw = caption_work(min(span[0], perf_a) if span[1] else perf_a, max(span[1], perf_b))
                if cw:
                    w_surface, w_id, w_source = cw
                if not entity and cands and block_id not in historical_blocks:
                    cands = [c for c in cands if not want_g or person_g.get(c) in (None, want_g)]
                    rk = key_of(role_s)
                    hits = [c for c in cands if (c, rk) in by_role]
                    exact = [c for c in hits if page["season"] in by_role[(c, rk)]]
                    pick = exact if len(exact) == 1 else (hits if len(hits) == 1 else [])
                    if pick:
                        entity = pick[0]
                        method = "spiski-credit-role-season" if len(exact) == 1 else "spiski-credit-role"
                    elif w_surface:
                        whits = [c for c in cands if (c, key_of(w_surface)) in by_work]
                        if len(whits) == 1:
                            entity, method = whits[0], "spiski-credit-work"
                prior_d = [d for d in dates if d[0] <= perf_a] or dates
                ord_m = re.match(r"\s*(\d+(?:-[яйе][яй]?|\s[яй])?)", body[perf_b:perf_b + 6])
                out.append({
                    "page_id": page_id, "block_id": block_id,
                    "season": page["season"], "city": page["city"],
                    "printed_folio": page["folio"] or "",
                    "date_undate": (prior_d[-1][3] if prior_d else None) or "",
                    "role_surface": role_s,
                    "performer_surface": ((hm.group(1) + " ") if hm else "") + person[4]
                                         + ((" " + ord_m.group(1)) if ord_m else ""),
                    "performer_person_id": entity,
                    "performer_candidates_n": person[6],
                    "performer_candidate_ids": person[7] or "",
                    "link_method": method or "unresolved",
                    "grammar": grammar,
                    "work_surface": w_surface, "work_id": w_id, "work_source": w_source,
                    "statement_kind": "dance" if is_dance_role(role_s) else "cast",
                })

            def add_dance(name: str, a: int, b: int, ppl: list) -> None:
                """A number named in a caption and danced by the people given."""
                name = name.strip(" .,;:«»„“")
                if len(name) < 2 or any(x["block_id"] == block_id and x["span"][0] <= a < x["span"][1]
                                        for x in dances):
                    return
                w_surface, w_id, w_source, iso_d, _ = work_and_date(a)
                dances.append({
                    "page_id": page_id, "block_id": block_id,
                    "season": page["season"], "city": page["city"],
                    "printed_folio": page["folio"] or "", "date_undate": iso_d,
                    "dance_surface": name, "printed_text": body[a:b].strip(" ,;."),
                    "source": "cast list", "span": (a, b),
                    "work_surface": w_surface, "work_id": w_id, "work_source": w_source,
                    "dancers": [{"surface": m[4], "entity": m[5] or "", "cand_n": m[6],
                                 "cand_ids": m[7] or "", "alternate": False,
                                 "lead": body[a:m[2]], "after": body[m[3]:m[3] + 8]} for m in ppl],
                })

            for pat in (CAPTION_GROUP, CAPTION_GROUP_COMMA):
                for gm in pat.finditer(masked_body):
                    if pat is CAPTION_GROUP and not PAREN_MANY.search(gm.group(2)):
                        continue   # one person in the bracket: CAPTION_ROLE_PAREN above
                    ppl = people_in(gm.start(2), gm.end(2))
                    left = body[gm.start(1):gm.end(1)]
                    if re.search(r"\sсъ\s", left) or len(ppl) < 2:
                        continue
                    # the item positions in the left half; leading items that are names (the
                    # ballet's authors before a comma, `М. Петипа и Л. Иванова, Аполлонъ и Флора`) drop
                    items, pos = [], gm.start(1)
                    for sep in list(ITEM_SPLIT.finditer(left)) + [None]:
                        end = gm.start(1) + sep.start() if sep else gm.end(1)
                        if body[pos:end].strip(" .,"):
                            items.append((pos, end))
                        pos = gm.start(1) + sep.end() if sep else gm.end(1)
                    while len(items) > len(ppl) and people_in(*items[0]):
                        items.pop(0)
                    # the author's name ending the line above, with no full stop, runs into the first role:
                    # `бал. М. Петипа` / `Louis XV et M-me de Pompadour (…)` (1899-00 SP p. 117; captions are
                    # reflowed onto one line). A name (with its initials) at the very start of the first item
                    # is dropped from it.
                    if items:
                        lead = people_in(*items[0])
                        if len(lead) == 1 \
                                and not re.sub(r"(?:\b[^\W\d_][.\u2024]\s*)+", "",
                                               masked_body[items[0][0]:lead[0][2]]).strip() \
                                and body[lead[0][3]:items[0][1]].strip(" .,"):
                            items[0] = (lead[0][3], items[0][1])
                    if len(items) >= 2 and len(items) == len(ppl):
                        if any(people_in(*it) for it in items):
                            continue
                        for (ia, ib), p in zip(items, ppl):
                            add_cast(body[ia:ib], p, "role-paren-paired", (gm.start(0), gm.end(0)))
                    elif len(items) == 1 and pat is CAPTION_GROUP and not people_in(*items[0]):
                        add_dance(body[items[0][0]:items[0][1]], items[0][0], gm.end(0), ppl)
            for pm in CAPTION_PERF_PAREN.finditer(masked_body):
                inner = body[pm.start(2):pm.end(2)].strip()
                if ROLE_ATTRIBUTION.search(inner) or CRAFT_SIDE.search(inner) or people_in(pm.start(2), pm.end(2)):
                    continue
                ppl = people_in(pm.start(1), pm.end(1))
                if len(ppl) == 1 and not is_dance_role(inner):
                    add_cast(inner, ppl[0], "performer-paren", (pm.start(0), pm.end(0)))
                elif ppl and re.search(r"\sи\s", body[pm.start(1):pm.end(1)]):
                    add_dance(inner, pm.start(2), pm.end(2), ppl)
            for vm in CAPTION_V_ROLI.finditer(masked_body):
                ppl = people_in(vm.start(1), vm.end(1))
                if len(ppl) == 1:
                    add_cast(body[vm.start(2):vm.end(2)], ppl[0], "performer-v-roli", (vm.start(0), vm.end(0)))
            for cm in CAPTION_COLUMN_ROLES.finditer(masked_body):
                roles = [(x.start(1) + cm.start(1), x.end(1) + cm.start(1))
                         for x in re.finditer(r"\(\s*([^()]+?)\s*\)", masked_body[cm.start(1):cm.end(1)])]
                # the names immediately before: the run of people since the last sentence break
                run_a = max(masked_body.rfind(".", 0, cm.start(1)) + 1, 0)
                ppl = people_in(run_a, cm.start(1))
                # nothing but the names, their honorifics and ordinals may stand before the brackets
                rest = list(masked_body[run_a:cm.start(1)])
                for m in ppl:
                    rest[m[2] - run_a:m[3] - run_a] = " " * (m[3] - m[2])
                rest = re.sub(r"(?i)г-жа|г-жи|г-нъ|гг?․|восп-ца|восп-къ|экст\S*|уч-къ|\d+(?:-[яйе][яй]?)?",
                              " ", "".join(rest))
                if len(ppl) >= 2 and len(ppl) == len(roles) and not rest.strip(" .,\n"):
                    for (ra, rb), p in zip(roles, ppl):
                        add_cast(body[ra:rb], p, "caption-columns", (run_a, cm.end(1)))
            for cp in caption_pairings.get(block_id, []):
                hits = [m for m in people_in(0, len(body)) if m[4] == cp["performer_surface"]]
                if len(hits) == 1:
                    n_before = len(out)
                    add_cast(cp["role_surface"], hits[0], "caption-paired-from-cast")
                    if len(out) > n_before:
                        cp_done.add((block_id, cp["role_surface"]))

        # Numbers printed `Name (муз. X)—dancers` (see DANCE_MUSIC_BRACKET).
        masked_b = mask_periods(body)
        for bm in DANCE_MUSIC_BRACKET.finditer(masked_b):
            if any(x["block_id"] == block_id and x["source"] == "cast list"
                   and x["span"][0] <= bm.end() and bm.start("name") < x["span"][1]
                   for x in dances):
                continue
            stop = DANCE_STOP.search(masked_b, bm.end())
            end = stop.start() if stop else len(body)
            dancers = []
            for m in ms:
                if m[1] != "person" or m[2] < bm.end() or m[3] > end:
                    continue
                if DANCE_CREATOR_CUE.search(body[max(bm.end(), m[2] - 30):m[2]]):
                    continue
                seg = body[bm.end():m[2]]
                dancers.append({"surface": m[4], "entity": m[5] or "",
                                "cand_n": m[6], "cand_ids": m[7] or "",
                                "alternate": seg.rfind("(") > seg.rfind(")"),
                                "lead": body[bm.start("name"):m[2]],
                                "after": body[m[3]:m[3] + 8]})
            if not dancers:
                continue
            name = NUMBER_LEAD.sub("", body[bm.start("name"):bm.end("name")]).strip(" ,«»„“\"")
            if len(name) < 2:
                continue
            w_surface, w_id, w_source, iso_d, _ = work_and_date(bm.start("name"))
            dances.append({
                "page_id": page_id, "block_id": block_id,
                "season": page["season"], "city": page["city"],
                "printed_folio": page["folio"] or "", "date_undate": iso_d,
                "dance_surface": name,
                "printed_text": body[bm.start("name"):end].strip(" ,;."),
                "source": "cast list", "span": (bm.start("name"), end),
                "work_surface": w_surface, "work_id": w_id,
                "work_source": w_source, "dancers": dancers,
            })

        # Named dances in this block with no cast list of their own: the
        # `dance_number` mentions («Grand pas de crotalès») and the quoted
        # dance names of docs/eval/review_dance_named.csv. One inside a
        # cast-list dance's span is that dance; its ballet from the list wins.
        seen_wd: collections.Counter = collections.Counter()
        for m in ms:
            if m[1] not in ("dance_number", "work"):
                continue
            key = None
            if m[1] == "work":
                occ = seen_wd[m[4]]
                seen_wd[m[4]] += 1
                key = (block_id, m[4], occ)
                if key not in named_dance:
                    continue
            parent = named_dance.get(key) if key else None
            inside = next((x for x in dances if x["block_id"] == block_id
                           and x["source"] == "cast list"
                           and x["span"][0] <= m[2] < x["span"][1]), None)
            # A row with a BLANK parent_work_id is a decision too: the dance has no parent
            # ballet (Фокинъ's concert «Лебедь», 1907-08; a separate divertissement), so it
            # gets no work rather than the block's or page's nearest one (RG 2026-11-25).
            if inside:
                if parent and parent[0]:
                    inside["work_id"], inside["work_surface"] = parent[0], parent[1]
                    inside["work_source"] = "named-dance list"
                elif parent:
                    inside["work_id"], inside["work_surface"] = "", ""
                    inside["work_source"] = "named-dance list: no parent"
                continue
            w_surface, w_id, w_source, iso_d, _ = work_and_date(m[2])
            if parent and parent[0]:
                w_surface, w_id, w_source = parent[1], parent[0], "named-dance list"
            elif parent:
                w_surface, w_id, w_source = "", "", "named-dance list: no parent"
            dances.append({
                "page_id": page_id, "block_id": block_id,
                "season": page["season"], "city": page["city"],
                "printed_folio": page["folio"] or "", "date_undate": iso_d,
                "dance_surface": m[4], "printed_text": m[4],
                "source": "named", "span": (m[2], m[3]),
                "work_surface": w_surface, "work_id": w_id,
                "work_source": w_source, "dancers": [],
            })

        # Composers of this block's numbers: a music cue inside the number's
        # own window -- its text, a bracket after its dancers, or the same
        # sentence (`«Les amours de Diane»—… —музыка варьяціи соч. Р. Дриго`)
        # -- and the names after the cue up to `)`, `—` or `;`. A whole
        # ballet's composer (`Балетъ … музыка Ц. Пуни`) is not a number's.
        bd = sorted((x for x in dances if x["block_id"] == block_id),
                    key=lambda x: x["span"][0])
        for i_d, x in enumerate(bd):
            nxt = bd[i_d + 1]["span"][0] if i_d + 1 < len(bd) else len(body)
            w_end = number_window_end(body, x["span"][1], min(nxt, x["span"][1] + 220))
            w_end = max(w_end, x["span"][1])
            comps = []
            for cue in MUSIC_CUE.finditer(body, x["span"][0], w_end):
                role = "arrangement" if cue.group("arr") else "music"
                stop = MUSIC_PHRASE_STOP.search(body, cue.end(), w_end)
                c_end = stop.start() if stop else w_end
                seg = body[cue.end():c_end]
                phrase = body[cue.start():c_end].strip(" ,.(")
                found = 0
                for tk in NAME_TOKEN.finditer(seg):
                    word = tk.group(0)
                    a_ = cue.end() + tk.start()
                    # initials (`Р.`, `А. Ѳ.`) and titles are not names
                    if body[a_ + len(word):a_ + len(word) + 1] == "." and len(word) <= 2:
                        continue
                    if word in MUSIC_NOT_NAME or len(word) < 3:
                        continue
                    m = next((m for m in ms if m[1] == "person" and m[2] <= a_ < m[3]), None)
                    ent = (m[5] or "") if m else ""
                    # a composer links only to someone known as one: a music
                    # credit in the productions lists, or a Musicians entry
                    if ent and ent not in composer_ok:
                        ent = ""
                    comps.append({"role": role, "surface": m[4] if m else word,
                                  "entity": ent, "cand_n": m[6] if m else 0,
                                  "cand_ids": (m[7] or "") if m else "", "phrase": phrase})
                    found += 1
                if not found and phrase:
                    comps.append({"role": role, "surface": "", "entity": "",
                                  "cand_n": 0, "cand_ids": "", "phrase": phrase})
            # dancers are never composers of the same number
            dset = {dn["surface"] for dn in x["dancers"]}
            x["composers"] = [c_ for c_ in comps if c_["surface"] not in dset]

    # Passages quoting an earlier year's cast (RG 2026-11-03, the 1875 «Голубая Георгина» cast in the 1904-05 review):
    # their rows take the quoted date, and their dancers are left unlinked (person mentions there are unlinked in
    # docs/eval/review_mention_links.csv). One row per block, in docs/eval/review_historical_passages.csv.
    # Each passage stores what it recalls -- recalled_date (a day, a month, a year, or a range 'a..b' for a succession of
    # casts), city, theatre, imperial_theatre, and the Repertoire event where there is one -- and coverage.recall_label
    # turns that into recall_scope: «before coverage» / «covered season» / «other theatre» / «undated» (RG 2026-12-23,
    # option 2; the same rule as review_credit). A row takes date_undate only from a full day.
    hist_path = Path("docs/eval/review_historical_passages.csv")
    hist_rows = ({r["block_id"]: r for r in csv.DictReader(open(hist_path, encoding="utf-8"))}
                 if hist_path.exists() else {})
    historical = {b: r for b, r in hist_rows.items() if r.get("scope", "whole") != "part"}
    full_day = re.compile(r"\d{4}-\d\d-\d\d$")

    def set_recall(x: dict, h: dict, d: str, event_id: str = "") -> None:
        x["recalled_date"] = d
        x["recalled_city"] = h.get("recalled_city", "")
        x["recalled_theatre"] = h.get("recalled_theatre", "")
        x["recalled_event_id"] = event_id
        x["recall_scope"] = recall_label(d, h.get("imperial_theatre", ""))

    seen_hist = set()
    for r in out:
        if r["block_id"] in historical:
            h = historical[r["block_id"]]
            r["date_undate"] = h["recalled_date"] if full_day.match(h["recalled_date"]) else ""
            set_recall(r, h, h["recalled_date"], h.get("recalled_event_id", ""))
            seen_hist.add(r["block_id"])
    for x in dances:
        if x["block_id"] in historical:
            h = historical[x["block_id"]]
            x["date_undate"] = h["recalled_date"] if full_day.match(h["recalled_date"]) else ""
            set_recall(x, h, h["recalled_date"], h.get("recalled_event_id", ""))
            x["historical"] = True; seen_hist.add(x["block_id"])
    for x in solos:
        if x["block_id"] in historical:
            h = historical[x["block_id"]]
            x["date_undate"] = h["recalled_date"] if full_day.match(h["recalled_date"]) else ""
            set_recall(x, h, h["recalled_date"], h.get("recalled_event_id", ""))
            seen_hist.add(x["block_id"])
    print(f"historical passages: {len(historical)} listed, {len(seen_hist)} with rows here")

    cp_missing = [(b, r["role_surface"]) for b, rs in caption_pairings.items() for r in rs
                  if (b, r["role_surface"]) not in cp_done]
    if cp_missing:
        raise SystemExit(f"{cp_path}: {len(cp_missing)} pairing(s) made no statement: {cp_missing[:5]}")
    if caption_pairings:
        print(f"caption pairings: {len(cp_done)} statements")

    # Row-level fixes (RG 2026-11-03, old-cast sweep follow-ups): docs/eval/review_assertion_overrides.csv, keyed by block,
    # role_surface and performer_surface ('*' = any). action set_date: the row takes `value` as its date (a block holding two
    # performances of different years, or a cast dated from a première mentioned in passing); action exclude: drop a row that
    # is not a role assertion (a misparsed sentence); action unlink_performer: keep the row, no performer link.
    # action recall_date (RG 2026-12-23, "Split it by date"): the row recalls a cast of its own date inside a passage
    # (`value`: a day, month, year or 'a..b'; 'none' = not a recall at all, e.g. a number said to survive to the present).
    # A role_surface 'dance:<name>' targets review_dance rows of that name instead, performer_surface '#n' the n-th such
    # number in the block. action set_work (RG 2026-12-23, "Yes, set the work"): `value` is 'work_id|printed title'; the
    # row takes that work (work_source 'curated'), for a list block whose own reading took a part name for the work.
    # Every override must match at least one row.
    def recall_override(r: dict, v: str) -> None:
        if v == "none":
            r["date_undate"] = ""
            for c_ in ("recall_scope", "recalled_date", "recalled_city", "recalled_theatre", "recalled_event_id"):
                r[c_] = ""
        else:
            r["date_undate"] = v if full_day.match(v) else ""
            set_recall(r, hist_rows.get(r["block_id"], {}), v)

    ov_path = Path("docs/eval/review_assertion_overrides.csv")
    if ov_path.exists():
        ovs = list(csv.DictReader(open(ov_path, encoding="utf-8")))
        hit = [0] * len(ovs); drop = set()
        for k, o in enumerate(ovs):
            if o["role_surface"].startswith("dance:"):
                same = sorted((x for x in dances if x["block_id"] == o["block_id"]
                               and x["dance_surface"] == o["role_surface"][6:]), key=lambda x: x["span"][0])
                for n_, x in enumerate(same, 1):
                    if o["performer_surface"] in ("*", f"#{n_}"):
                        hit[k] += 1
                        if o["action"] != "recall_date":
                            raise SystemExit(f"{ov_path}: dance rows take only recall_date, not {o['action']!r}")
                        recall_override(x, o["value"])
                continue
            for i, r in enumerate(out):
                if (r["block_id"] == o["block_id"] and o["role_surface"] in ("*", r["role_surface"])
                        and o["performer_surface"] in ("*", r["performer_surface"])):
                    hit[k] += 1
                    if o["action"] == "set_date":
                        r["date_undate"] = o["value"]
                        if r.get("recall_scope"):
                            set_recall(r, hist_rows.get(r["block_id"], {}), o["value"])
                    elif o["action"] == "recall_date":
                        recall_override(r, o["value"])
                    elif o["action"] == "set_work":
                        wid, _, wsurf = o["value"].partition("|")
                        r["work_id"], r["work_surface"], r["work_source"] = wid, wsurf, "curated"
                    elif o["action"] == "exclude":
                        drop.add(i)
                    elif o["action"] == "unlink_performer":
                        # RG 2026-11-24: keep the assertion, drop a performer the roster-credit
                        # fallback picked without proof (another season, another part)
                        r["performer_person_id"], r["link_method"] = "", "curated-unlink"
                    else:
                        raise SystemExit(f"{ov_path}: unknown action {o['action']!r}")
        missing = [(o["block_id"], o["role_surface"], o["performer_surface"]) for o, n in zip(ovs, hit) if not n]
        if missing:
            raise SystemExit(f"{ov_path}: {len(missing)} override(s) match no row: {missing[:5]}")
        out = [r for i, r in enumerate(out) if i not in drop]
        print(f"assertion overrides: {len(ovs)} rows, {sum(hit)} assertions touched, {len(drop)} dropped")

    # Statements the reader cannot make, added by hand (RG 2026-12-23, "Add all 12"): the bracketed later casts of the
    # 1902-03 «Спящая красавица» list («При первомъ и послѣдующихъ представленіяхъ…», «Бріанца (г-жа Дель Эра (1892 г.)
    # …»). docs/eval/review_assertion_additions.csv; each takes page, season and work from the block's other statements,
    # its own recalled_date (blank = undated), and a performer only where the date makes the identity certain.
    add_path = Path("docs/eval/review_assertion_additions.csv")
    if add_path.exists():
        adds = list(csv.DictReader(open(add_path, encoding="utf-8")))
        for ad in adds:
            tmpl = next((r for r in out if r["block_id"] == ad["block_id"] and r["statement_kind"] == "cast"), None)
            if tmpl is None:
                raise SystemExit(f"{add_path}: no statement in {ad['block_id']} to take page and work from")
            d, pid = ad["recalled_date"].strip(), ad["performer_person_id"].strip()
            row = {k: tmpl[k] for k in ("page_id", "block_id", "season", "city", "printed_folio",
                                        "work_surface", "work_id", "work_source")}
            row.update({"date_undate": d if full_day.match(d) else "", "role_surface": ad["role_surface"],
                        "performer_surface": ad["performer_surface"], "performer_person_id": pid,
                        "performer_candidates_n": "1" if pid else "0", "performer_candidate_ids": pid,
                        "link_method": "curated" if pid else "unresolved",
                        # grammar column optional: blank = a bracketed later cast; the 14 premiere-cast
                        # parts the reader missed are "premiere cast, hand-added" (RG 2026-12-24)
                        "grammar": (ad.get("grammar") or "").strip() or "bracketed later cast",
                        "statement_kind": "cast"})
            set_recall(row, hist_rows.get(ad["block_id"], {}), d, ad.get("recalled_event_id", "").strip())
            out.append(row)
        print(f"assertion additions: {len(adds)} rows")

    # A row in a passage only partly quoting an old cast (scope 'part') is a recall when its date falls before the
    # review's season; it takes the passage's place. Whole-passage rows were labelled above.
    def season_start(s: str) -> str:
        return f"{s[:4]}-08-01"
    n_part = 0
    for rows_ in (out, dances, solos):
        for r in rows_:
            h = hist_rows.get(r["block_id"])
            if (h and not r.get("recall_scope") and h.get("scope") == "part" and r.get("date_undate")
                    and r["date_undate"] < season_start(r["season"])):
                set_recall(r, h, r["date_undate"]); n_part += 1
    early = [r for rows_ in (out, dances, solos) for r in rows_
             if r.get("date_undate") and r["date_undate"] < season_start(r["season"]) and not r.get("recall_scope")]
    print(f"recall labels: {sum(1 for rows_ in (out, dances, solos) for r in rows_ if r.get('recall_scope')):,} rows "
          f"({n_part} from partial passages); {len(early)} dated before their review's season with no label")

    a.out.parent.mkdir(parents=True, exist_ok=True)
    cols = ["page_id", "block_id", "season", "city", "printed_folio", "date_undate",
            "role_surface", "performer_surface", "performer_person_id",
            "performer_candidates_n", "performer_candidate_ids", "link_method",
            "grammar", "work_surface", "work_id", "work_source", "statement_kind",
            "recall_scope", "recalled_date", "recalled_city", "recalled_theatre", "recalled_event_id"]

    # Ids are kept stable across rebuilds: a row that was already in the table
    # (same block, role, performer, grammar) keeps its assertion_id, and new
    # rows are numbered after the highest id ever used. Docs and worklists cite
    # assertion_ids (#159), and the `г.` fix of 2026-10-22 added rows that a
    # plain row_number() would have interleaved, renumbering everything after.
    def perf_key(ps: str) -> str:
        # the surname, so `Кузнецова` (cut short by the old `г.` bug) and
        # `г. Кузнецова` are the same row
        t = re.sub(r"^(?:[,;]\s*)?(?:[иа]\s+)?", "", ps or "").strip()
        return performer_name(t, known_surnames) or key_of(t)

    prev: dict[tuple, list[int]] = collections.defaultdict(list)
    prev_max = 0
    if con.execute("""SELECT 1 FROM information_schema.tables WHERE
            table_schema = 'research' AND table_name = 'review_assertion'""").fetchone():
        for aid, bid, rs, ps, gr in con.execute("""SELECT assertion_id, block_id,
                role_surface, performer_surface, grammar
                FROM research.review_assertion ORDER BY assertion_id""").fetchall():
            prev[(bid, rs, perf_key(ps), gr)].append(int(aid))
            prev_max = max(prev_max, int(aid))
    # the 13 solo rows that left this table on 2026-10-22 held ids up to 1741;
    # never hand those out again
    prev_max = max(prev_max, 1952 if prev else 0)
    # A stored high-water mark: the highest id EVER issued, so an id retired
    # (the 481 dance rows of 2026-10-26, Головъ's craft rows 3184-3185) is
    # never handed to a different statement later -- docs and worklists cite
    # these ids. 3185 is the highest issued before the mark existed.
    if con.execute("""SELECT 1 FROM information_schema.tables WHERE
            table_schema = 'entities' AND table_name = 'review_assertion_id_watermark'""").fetchone():
        prev_max = max(prev_max, con.execute(
            "SELECT max(max_id) FROM entities.review_assertion_id_watermark").fetchone()[0] or 0)
    if prev:
        prev_max = max(prev_max, 3185)
    order = sorted(range(len(out)), key=lambda i: (out[i]["page_id"],
                   out[i]["block_id"], out[i]["role_surface"]))
    fresh = prev_max
    kept_ids = new_ids = 0
    for i in order:
        r = out[i]
        if r["statement_kind"] != "cast":
            r["assertion_id"] = ""
            continue
        k = (r["block_id"], r["role_surface"], perf_key(r["performer_surface"]),
             r["grammar"])
        if prev.get(k):
            r["assertion_id"] = prev[k].pop(0)
            kept_ids += 1
        elif prev:
            fresh += 1
            r["assertion_id"] = fresh
            new_ids += 1
        else:
            r["assertion_id"] = ""
    dropped_ids = sorted(x for v in prev.values() for x in v)
    if prev:
        con.execute("""CREATE OR REPLACE TABLE entities.review_assertion_id_watermark (
            max_id BIGINT NOT NULL, note VARCHAR)""")
        con.execute("INSERT INTO entities.review_assertion_id_watermark VALUES (?, ?)",
                    [max(prev_max, fresh), "highest review_assertion.assertion_id ever issued; "
                     "new rows are numbered above it (build_review_assertions.py)"])
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["assertion_id"] + cols, restval="")
        w.writeheader()
        w.writerows(out)

    con.execute("DROP TABLE IF EXISTS research.review_assertion")
    con.execute("""
        CREATE TABLE research.review_assertion (
            assertion_id            BIGINT PRIMARY KEY,
            page_id                 VARCHAR NOT NULL,
            block_id                VARCHAR NOT NULL,
            season                  VARCHAR NOT NULL,
            city                    VARCHAR NOT NULL,
            printed_folio           VARCHAR,
            date_undate             VARCHAR,
            role_surface            VARCHAR NOT NULL,
            performer_surface       VARCHAR NOT NULL,
            performer_person_id     VARCHAR,
            performer_candidates_n  INTEGER,
            performer_candidate_ids VARCHAR,
            link_method             VARCHAR,
            grammar                 VARCHAR,
            work_surface            VARCHAR,
            work_id                 VARCHAR,
            work_source             VARCHAR,
            event_id                VARCHAR,
            event_match_note        VARCHAR,
            recall_scope            VARCHAR,
            recalled_date           VARCHAR,
            recalled_city           VARCHAR,
            recalled_theatre        VARCHAR,
            recalled_event_id       VARCHAR
        )
    """)
    con.execute(f"""
        INSERT INTO research.review_assertion
        SELECT * EXCLUDE (statement_kind) FROM (
          SELECT coalesce(CAST(nullif(assertion_id, '') AS BIGINT),
                          row_number() OVER (ORDER BY page_id, block_id, role_surface)),
                 page_id, block_id, season, city, nullif(printed_folio, ''),
                 nullif(date_undate, ''), role_surface,
                 performer_surface, nullif(performer_person_id, ''),
                 CAST(performer_candidates_n AS INTEGER),
                 nullif(performer_candidate_ids, ''), link_method, grammar,
                 nullif(work_surface, ''), nullif(work_id, ''),
                 nullif(work_source, ''), NULL AS event_id, NULL AS event_match_note,
                 nullif(recall_scope, ''), nullif(recalled_date, ''), nullif(recalled_city, ''), nullif(recalled_theatre, ''), nullif(recalled_event_id, ''), statement_kind
          FROM read_csv('{a.out.as_posix()}', header=true, all_varchar=true))
        WHERE statement_kind = 'cast'
    """)
    # The Repertoire event a dated cast statement describes (RG 2026-11-04, research-layer review: "Yes, link them"):
    # linked only when the city and date name exactly one performed event whose bill carries the statement's work (or an
    # excerpt of it). Otherwise event_id stays NULL and event_match_note says why. The event side is `date`, the scan-verified
    # day, not `date_undate`, the day as printed (1899-00 Moscow prints «25 Понед.» for 14 Feb 1900; review-date sweep 2026-11-30).
    con.execute("""
        CREATE OR REPLACE TEMP TABLE assertion_event AS
        WITH perf AS (
            SELECT e.event_id, e.city, e.date AS event_date, CAST(p.work_id AS VARCHAR) AS wid,
                   CAST(w.excerpt_of_work_id AS VARCHAR) AS parent
            FROM research.performance p JOIN research.event e USING (event_id) JOIN research.work w USING (work_id)
            WHERE e.event_status = 'performed')
        SELECT a.assertion_id,
               (SELECT count(*) FROM research.event e WHERE e.city = a.city AND e.date = a.date_undate
                  AND e.event_status = 'performed') AS n_day,
               (SELECT count(DISTINCT p.event_id) FROM perf p WHERE p.city = a.city AND p.event_date = a.date_undate
                  AND (p.wid = a.work_id OR p.parent = a.work_id)) AS n_work,
               (SELECT min(p.event_id) FROM perf p WHERE p.city = a.city AND p.event_date = a.date_undate
                  AND (p.wid = a.work_id OR p.parent = a.work_id)) AS ev
        FROM research.review_assertion a WHERE a.date_undate IS NOT NULL""")
    con.execute("""
        UPDATE research.review_assertion SET
            event_id = CASE WHEN x.n_work = 1 AND research.review_assertion.work_id IS NOT NULL THEN x.ev END,
            event_match_note = CASE
                WHEN research.review_assertion.work_id IS NULL THEN 'not linked: the statement has no work'
                WHEN x.n_work = 1 THEN 'linked: the only performed event that day in this city with this work'
                WHEN x.n_work > 1 THEN 'not linked: ' || x.n_work || ' events that day with this work'
                WHEN x.n_day = 0 THEN 'not linked: no performed Repertoire event in this city that day'
                ELSE 'not linked: events that day, none with this work' END
        FROM assertion_event x WHERE x.assertion_id = research.review_assertion.assertion_id""")
    con.execute("""UPDATE research.review_assertion SET event_match_note = 'not linked: the statement carries no date'
                   WHERE date_undate IS NULL""")
    n_ev = con.execute("SELECT count(event_id) FROM research.review_assertion").fetchone()[0]
    print(f"  cast statements linked to a Repertoire event: {n_ev:,}")

    # --- instrument solos: their own table (RG 2026-10-22) ---
    solo_csv = a.out.with_name("review_solo.csv")
    solo_cols = ["page_id", "block_id", "season", "city", "printed_folio",
                 "date_undate", "instrument_surface", "performer_surface",
                 "printed_text", "performer_person_id", "performer_candidates_n",
                 "performer_candidate_ids", "link_method", "work_surface",
                 "work_id", "work_source", "recall_scope", "recalled_date", "recalled_city", "recalled_theatre", "recalled_event_id"]
    with open(solo_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=solo_cols, restval="", extrasaction="ignore")
        w.writeheader()
        w.writerows(solos)
    con.execute("DROP TABLE IF EXISTS research.review_solo")
    con.execute("""
        CREATE TABLE research.review_solo (
            solo_id                 BIGINT PRIMARY KEY,
            page_id                 VARCHAR NOT NULL,
            block_id                VARCHAR NOT NULL,
            season                  VARCHAR NOT NULL,
            city                    VARCHAR NOT NULL,
            printed_folio           VARCHAR,
            date_undate             VARCHAR,
            instrument_surface      VARCHAR NOT NULL,
            performer_surface       VARCHAR NOT NULL,
            printed_text            VARCHAR NOT NULL,
            performer_person_id     VARCHAR,
            performer_candidates_n  INTEGER,
            performer_candidate_ids VARCHAR,
            link_method             VARCHAR,
            work_surface            VARCHAR,
            work_id                 VARCHAR,
            work_source             VARCHAR,
            recall_scope            VARCHAR,
            recalled_date           VARCHAR,
            recalled_city           VARCHAR,
            recalled_theatre        VARCHAR,
            recalled_event_id       VARCHAR
        )
    """)
    con.execute(f"""
        INSERT INTO research.review_solo
        SELECT row_number() OVER (ORDER BY page_id, block_id, printed_text,
                                  performer_surface),
               page_id, block_id, season, city, nullif(printed_folio, ''),
               nullif(date_undate, ''), instrument_surface, performer_surface,
               printed_text, nullif(performer_person_id, ''),
               CAST(nullif(performer_candidates_n, '') AS INTEGER),
               nullif(performer_candidate_ids, ''), link_method,
               nullif(work_surface, ''), nullif(work_id, ''),
               nullif(work_source, ''),
               nullif(recall_scope, ''), nullif(recalled_date, ''), nullif(recalled_city, ''), nullif(recalled_theatre, ''), nullif(recalled_event_id, '')
        FROM read_csv('{solo_csv.as_posix()}', header=true, all_varchar=true)
    """)
    n_solo, n_solo_linked = con.execute("""SELECT count(*),
        count(performer_person_id) FROM research.review_solo""").fetchone()

    # --- dance numbers: one row per printed occurrence (RG 2026-10-26) ---
    dances.sort(key=lambda x: (x["page_id"], x["block_id"], x["span"][0]))
    con.execute("DROP TABLE IF EXISTS research.review_dance_performer")
    con.execute("DROP TABLE IF EXISTS research.review_dance")
    con.execute("""
        CREATE TABLE research.review_dance (
            dance_id        BIGINT PRIMARY KEY,
            page_id         VARCHAR NOT NULL,
            block_id        VARCHAR NOT NULL,
            season          VARCHAR NOT NULL,
            city            VARCHAR NOT NULL,
            printed_folio   VARCHAR,
            date_undate     VARCHAR,
            dance_surface   VARCHAR NOT NULL,
            printed_text    VARCHAR NOT NULL,
            source          VARCHAR NOT NULL,
            work_surface    VARCHAR,
            work_id         VARCHAR,
            work_source     VARCHAR,
            n_performers    INTEGER,
            recall_scope      VARCHAR,
            recalled_date     VARCHAR,
            recalled_city     VARCHAR,
            recalled_theatre  VARCHAR,
            recalled_event_id VARCHAR
        )""")
    con.execute("""
        CREATE TABLE research.review_dance_performer (
            dance_id                BIGINT NOT NULL,
            position                INTEGER NOT NULL,
            performer_surface       VARCHAR NOT NULL,
            performer_person_id     VARCHAR,
            performer_candidates_n  INTEGER,
            performer_candidate_ids VARCHAR,
            is_alternate            BOOLEAN,
            link_method             VARCHAR,
            PRIMARY KEY (dance_id, position)
        )""")
    ties = resolve_dancer_ties(con, dances)
    print("dancer ties settled: " + ", ".join(f"{k} {v}" for k, v in sorted(ties.items())))
    drows, prows = [], []
    for i, x in enumerate(dances, 1):
        drows.append((i, x["page_id"], x["block_id"], x["season"], x["city"],
                      x["printed_folio"] or None, x["date_undate"] or None,
                      x["dance_surface"], x["printed_text"] or x["dance_surface"],
                      x["source"], x["work_surface"] or None, x["work_id"] or None,
                      x["work_source"] or None, len(x["dancers"]),
                      *[x.get(c_) or None for c_ in ("recall_scope", "recalled_date", "recalled_city",
                                                     "recalled_theatre", "recalled_event_id")]))
        for j, dn in enumerate(x["dancers"], 1):
            prows.append((i, j, dn["surface"], dn["entity"] or None,
                          int(dn["cand_n"]) if str(dn["cand_n"] or "").isdigit() else None,
                          dn["cand_ids"] or None, dn["alternate"], dn["method"] or None))
    if drows:
        con.executemany("INSERT INTO research.review_dance VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", drows)
    if prows:
        con.executemany("INSERT INTO research.review_dance_performer VALUES (?,?,?,?,?,?,?,?)", prows)
    # composers (and arrangers) of the numbers, as the review prints them
    con.execute("DROP TABLE IF EXISTS research.review_dance_composer")
    con.execute("""
        CREATE TABLE research.review_dance_composer (
            dance_id                BIGINT NOT NULL,
            position                INTEGER NOT NULL,
            role                    VARCHAR NOT NULL,
            name_surface            VARCHAR,
            person_id               VARCHAR,
            person_candidates_n     INTEGER,
            person_candidate_ids    VARCHAR,
            printed_phrase          VARCHAR NOT NULL,
            PRIMARY KEY (dance_id, position)
        )""")
    crows = []
    for i, x in enumerate(dances, 1):
        for j, cp in enumerate(x.get("composers", []), 1):
            crows.append((i, j, cp["role"], cp["surface"] or None, cp["entity"] or None,
                          int(cp["cand_n"]) if str(cp["cand_n"] or "").isdigit() else None,
                          cp["cand_ids"] or None, cp["phrase"]))
    if crows:
        con.executemany("INSERT INTO research.review_dance_composer VALUES (?,?,?,?,?,?,?,?)", crows)
    print(f"{len(crows):,} composer/arranger rows -> research.review_dance_composer "
          f"({sum(1 for r in crows if r[4]):,} linked, on "
          f"{len({r[0] for r in crows}):,} dances)")
    print(f"\n{len(drows):,} dance occurrences -> research.review_dance "
          f"({sum(1 for x in dances if x['source'] == 'cast list'):,} from cast lists, "
          f"{sum(1 for x in dances if x['work_id']):,} with a ballet); "
          f"{len(prows):,} dancers -> research.review_dance_performer "
          f"({sum(1 for r in prows if r[3]):,} linked)")
    dated = con.execute("""SELECT count(*) FROM research.review_assertion
                           WHERE date_undate IS NOT NULL""").fetchone()[0]
    linked = con.execute("""SELECT count(*) FROM research.review_assertion
                            WHERE performer_person_id IS NOT NULL""").fetchone()[0]
    withwork = con.execute("""SELECT count(*) FROM research.review_assertion
                              WHERE work_id IS NOT NULL""").fetchone()[0]

    print(f"\n{skipped_foreign:,} block(s) skipped as the previous review's tail")
    n_cast = sum(1 for r in out if r["statement_kind"] == "cast")
    print(f"{n_pairs:,} role-performer pairs -> {n_cast:,} assertions "
          f"(+{sum(1 for r in out if r['statement_kind'] == 'instrument solo'):,} solo-shaped "
          f"pairs left to review_solo, {sum(1 for r in out if r['statement_kind'] == 'dance'):,} "
          f"dance-shaped pairs to review_dance)")
    print(f"  performer already linked by the matcher : {already:,}")
    print(f"  NEWLY resolved by the spiski credit     : {resolved_by_credit:,}")
    print(f"  still unresolved                        : {unresolved:,}")
    print(f"\n  with a performer entity : {linked:,}")
    print(f"  with a work entity      : {withwork:,}"
          f"  (of which {inherited:,} inherited from earlier on the page)")
    print(f"  with a resolved DATE    : {dated:,}")
    if prev or dropped_ids:
        print(f"\nassertion ids: {kept_ids:,} kept, {new_ids:,} new (from "
              f"{prev_max + 1:,}), {len(dropped_ids):,} earlier rows gone: "
              f"{dropped_ids[:40]}")
    print(f"\n{n_solo:,} instrument solos ({n_solo_linked:,} with a player "
          f"entity) -> {solo_csv} and research.review_solo")
    print(f"\n-> {a.out} and research.review_assertion")
    con.close()


if __name__ == "__main__":
    main()
