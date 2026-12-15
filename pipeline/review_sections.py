#!/usr/bin/env python3
"""Which blocks on a review's first and last page belong to a NEIGHBOURING review.

An issue often packs two reviews onto one printed page, and the same printed
page is scanned into both PDFs, so a review can open with the tail of the
previous section (opera roster changes before a ballet review, drama
criticism before another) and run on into the next one. 17 of 46 reviews
open that way.

The rule was written for `build_bilingual.py` on 2026-10-06 and lived only
there, which meant the presentation layer dropped those paragraphs while the
mention layer went on attributing their names to the wrong review's season
and genre -- `Г. Петровскій въ роли судебнаго слѣдователя`, from the Tolstoy
/ Meyerhold drama notice, counted as a 1910-11 Moscow *ballet* person. Moved
here so there is one definition and both layers obey it.

**PARAGRAPHS ONLY, and the exceptions are the point.** A blanket "drop
everything before the section heading" is wrong in four reviews: three open
with a plate caption belonging to the review it INTRODUCES (1902-03 SP
Opera's first block is a «Сервилія» plate, above the ОПЕРА heading), and
1910-11 Moscow Ballet would lose its own parent title `ОБЗОРЪ СЕЗОНА
1910—1911 г.—МОСКВА`. Figures and headings before the section heading are
kept; only paragraphs are dropped.

Nothing is destroyed: `merged_full/review_block.csv` keeps every block, and
this is a read-time filter both consumers apply.
"""
from __future__ import annotations

import re

#: blocks that belong to a photographic plate rather than the running review
PLATE = {"figure"}
#: a review's own section heading, as printed
SECTION_HEADING = {"балетъ", "опера", "драма"}
#: genre -> the heading word that is this review's OWN, for the run-on case.
#: Not applied to the combined "All" volumes, which legitimately hold both.
OWN_HEADING = {"Ballet": "балетъ", "Opera": "опера"}
#: headings that open the FRENCH-TROUPE review run on after a review's last
#: page (RG 2026-11-25: drop them). Prefix match, lower-case. NOT «французская
#: труппа»: that is the running head of 1910-11 SP Ballet p. 140, which sits
#: above the ballet review's own last paragraphs.
FOREIGN_HEADING_PREFIXES = ("французскій театръ", "михайловскій театръ",
                            "спектакли французской труппы")
#: headings that open the GERMAN-TROUPE review run on after a review's last
#: page (RG 2026-12-15: drop it, as the French tails). Unlike the French ones
#: this exact text is ALSO the page's running head (1911-12 SP Ballet p. 102
#: prints «НѢМЕЦКІЕ СПЕКТАКЛИ.» at the top, above the ballet's last paragraphs,
#: and again as the German section's title), so it counts only once a
#: paragraph has come before it on the page.
RUN_ON_HEADING_PREFIXES = ("нѣмецкіе спектакли",)


def _heading_word(block: dict) -> str | None:
    if block.get("block_type") != "heading":
        return None
    return (block.get("text") or "").strip().strip(".").strip().lower()


def section_heading_index(blocks: list[dict]) -> int | None:
    """Index of the review's own section heading, if present.

    The LAST such heading on the page: a page shared with the previous review
    can carry a section word as its running head above that review's tail
    (1911-12 Moscow Ballet p. 150 prints «БАЛЕТЪ.» over the end of Энгель's
    opera review, then «БАЛЕТЪ.» again as the ballet's own title)."""
    found = None
    for i, b in enumerate(blocks):
        if _heading_word(b) in SECTION_HEADING:
            found = i
    return found


def foreign_heading_index(blocks: list[dict], own: str | None) -> int | None:
    """Index where a DIFFERENT section begins on this review's last page."""
    if not own:
        return None
    for i, b in enumerate(blocks):
        t = _heading_word(b)
        if t in SECTION_HEADING and t != own:
            return i
        if t and t.startswith(FOREIGN_HEADING_PREFIXES):
            return i
        if (t and t.startswith(RUN_ON_HEADING_PREFIXES)
                and any(x.get("block_type") == "paragraph" for x in blocks[:i])):
            return i
    return None


def foreign_block_indices(page_blocks: list[dict], *, is_first_page: bool,
                          is_last_page: bool, genre: str | None) -> set[int]:
    """Indices of blocks on this page that belong to a neighbouring review."""
    out: set[int] = set()
    if is_first_page:
        h = section_heading_index(page_blocks)
        if h:
            for bi, b in enumerate(page_blocks[:h]):
                if b.get("block_type") not in PLATE and b.get("block_type") != "heading":
                    out.add(bi)
    if is_last_page:
        f = foreign_heading_index(page_blocks, OWN_HEADING.get(genre or ""))
        if f is not None:
            out.update(range(f, len(page_blocks)))
    return out


#: a plain list marker («1)», «12.», «а)», «I.»): language-neutral, so the
#: reading files copy it onto the English as well as the Russian.
_SHORT_MARKER = re.compile(r"[\dIVXLCабвгдежзa-h]{1,4}[).]|[\dIVX]{1,4}")


def is_short_marker(enumerator: str) -> bool:
    return bool(_SHORT_MARKER.fullmatch((enumerator or "").strip()))


def block_body(b: dict) -> str:
    """A block's full running text, INCLUDING an enumerated item's marker.

    The extraction puts a list item's marker in `enumerator`, and sometimes
    more than a marker: «Pas de séduction», «Дѣйствіе I.», and for six 1894-95
    Moscow opera debut items the WHOLE text (their `text` is empty). Until
    2026-11-25 the reading files and the translator read `text` only, so those
    words were missing from both.
    """
    if b.get("block_type") == "figure":
        return b.get("caption_text") or ""
    text = b.get("text") or ""
    e = (b.get("enumerator") or "").strip()
    if b.get("block_type") != "enumerated_list" or not e:
        return text
    if not text.strip():
        return e
    t = text.lstrip()
    if t.startswith(e):          # the text already repeats it («Grand pas…»)
        return text
    joiner = "" if e.endswith(("«", "„", "(")) or t[:1] in ",.;:—–-»“)" else " "
    return e + joiner + t
