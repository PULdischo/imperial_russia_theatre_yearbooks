"""Land the Season Review verbatim text and its mention layer in the DuckDB file.

Closes deferred item §12.5 (docs/season_reviews.md): until now the reviews were
CSV-only, so 27,085 mentions could not be joined to the 3,243 people and 3,190
works they point at. Everything else in this project is queryable; this makes
the reviews queryable too.

Placement follows the existing four-layer architecture rather than inventing a
fifth:

- **`raw.review_page` / `raw.review_block`** -- one row per printed page and
  per printed block, verbatim, page-centric, never hand-edited. The same
  contract as `raw.person_entry` and `raw.event_entry`.
- **`entities.review_mention`** -- the record-linkage layer: a surface string,
  its candidate entity ids, the method that linked it and the confidence. This
  is working crosswalk state with review queues attached, exactly what
  `entities` already holds for `person_link` and `work_link`, and like them it
  is **not published**.

`research` gets nothing here. A mention is not a research fact; the research
fact is the assertion built from it (performer -> role -> work -> date), and
that is `build_review_assertions.py`.

DuckDB specifics that shape the DDL below. Two are already known to this
project: there is no `ALTER TABLE ADD FOREIGN KEY`, and `UPDATE` is rejected on
any table whose primary key has an incoming foreign key -- hence `CREATE TABLE`
with inline constraints plus `INSERT INTO ... SELECT`, never
`CREATE TABLE AS SELECT` plus `ALTER`. A third turned up here and is worth
adding to the list: **a foreign key cannot cross schemas** ("Creating foreign
keys across different schemas or catalogs is not supported"), so
`entities.review_mention.block_id` cannot reference `raw.review_block`. It is a
plain column, and referential integrity is asserted after loading instead.

Safe to re-run: it drops and rebuilds only its own three tables, in dependency
order, and touches nothing else in the file.

Usage:
    uv run python pipeline/build_reviews_duckdb.py \
        --reviews-dir outputs/reviews/merged_full \
        --mentions-dir outputs/reviews/mentions \
        --db outputs/reviews/db/imperial_theaters_reviews.duckdb
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

import duckdb

# dropped in this order: children before parents
DROP_ORDER = ["entities.review_mention", "raw.review_block", "raw.review_page"]

DDL_PAGE = """
CREATE TABLE raw.review_page (
    page_id                 VARCHAR PRIMARY KEY,
    season                  VARCHAR NOT NULL,
    city                    VARCHAR NOT NULL,
    genre                   VARCHAR NOT NULL,
    printed_folio           VARCHAR,
    tailpiece_present       BOOLEAN,
    no_text                 BOOLEAN,
    copy_artifacts          VARCHAR,
    reading_order_uncertain BOOLEAN,
    n_blocks                INTEGER,
    n_chars                 INTEGER
)
"""

DDL_BLOCK = """
CREATE TABLE raw.review_block (
    block_id         VARCHAR PRIMARY KEY,
    page_id          VARCHAR NOT NULL REFERENCES raw.review_page(page_id),
    block_index      INTEGER NOT NULL,
    block_type       VARCHAR NOT NULL,
    enumerator       VARCHAR,
    figure_subtype   VARCHAR,
    caption_vertical BOOLEAN,
    footnote_marker  VARCHAR,
    text             VARCHAR,
    caption_text     VARCHAR
)
"""

DDL_MENTION = """
CREATE TABLE entities.review_mention (
    mention_id       BIGINT PRIMARY KEY,
    -- no REFERENCES: DuckDB refuses a foreign key across schemas
    -- ("Creating foreign keys across different schemas or catalogs is not
    -- supported"), the same reason entities.work.excerpt_of_work_id is a plain
    -- column. The relationship to raw.review_block is enforced by the
    -- post-load check below instead.
    block_id         VARCHAR NOT NULL,
    page_id          VARCHAR NOT NULL,
    season           VARCHAR NOT NULL,
    city             VARCHAR NOT NULL,
    mention_type     VARCHAR NOT NULL,
    char_start       INTEGER NOT NULL,
    char_end         INTEGER NOT NULL,
    surface          VARCHAR NOT NULL,
    normalised       VARCHAR,
    entity_id        VARCHAR,
    candidates_n     INTEGER,
    candidate_ids    VARCHAR,
    link_method      VARCHAR,
    link_confidence  VARCHAR,
    evidence         VARCHAR,
    rank_reason      VARCHAR,
    -- why a WORK mention is unlinked (RG 2026-10-26), so the open count
    -- shows only what still needs a decision; NULL when linked or unsorted
    unlinked_reason  VARCHAR
)
"""

# Reasons for unlinked work mentions sorted by hand (scan or text checked),
# keyed like the link overrides: block_id + surface + occurrence among the
# block's work mentions of that surface. Two rules cover the rest.
UNLINKED_REASONS = Path("docs/eval/review_work_unlinked_reasons.csv")
BARE_REASON = "unquoted word (role name or ordinary word)"
DIVERT_REASON = "divertissement (awaiting RG)"



def set_unlinked_reasons(con) -> None:
    unlinked = "mention_type = 'work' AND coalesce(entity_id, '') = ''"
    con.execute(f"""UPDATE entities.review_mention SET unlinked_reason = '{BARE_REASON}'
                    WHERE {unlinked} AND rank_reason = 'bare-not-ballet'""")
    con.execute(f"""UPDATE entities.review_mention SET unlinked_reason = '{DIVERT_REASON}'
                    WHERE {unlinked} AND surface ILIKE 'Дивертис%'""")
    if UNLINKED_REASONS.exists():
        with open(UNLINKED_REASONS, encoding="utf-8") as f:
            rows = [(r["block_id"], r["surface"], int(r["occurrence"]), r["reason"])
                    for r in csv.DictReader(f)]
        con.execute("CREATE TEMP TABLE _reason (block_id VARCHAR, surface VARCHAR, occ INTEGER, reason VARCHAR)")
        con.executemany("INSERT INTO _reason VALUES (?, ?, ?, ?)", rows)
        con.execute(f"""
            CREATE TEMP TABLE _occ AS
            SELECT mention_id, block_id, surface, entity_id,
                   row_number() OVER (PARTITION BY block_id, surface ORDER BY char_start) - 1 AS occ
            FROM entities.review_mention WHERE mention_type = 'work'""")
        bad = con.execute("""
            SELECT r.block_id, r.surface, r.occ FROM _reason r
            LEFT JOIN _occ o USING (block_id, surface, occ)
            WHERE o.mention_id IS NULL OR coalesce(o.entity_id, '') <> ''""").fetchall()
        if bad:
            raise SystemExit(f"{UNLINKED_REASONS}: {len(bad)} row(s) match no unlinked "
                             f"work mention -- re-check: {bad[:5]}")
        con.execute("""
            UPDATE entities.review_mention m SET unlinked_reason = r.reason
            FROM _occ o JOIN _reason r USING (block_id, surface, occ)
            WHERE m.mention_id = o.mention_id""")
    for reason, n in con.execute(f"""
            SELECT coalesce(unlinked_reason, '(unsorted)'), count(*) FROM entities.review_mention
            WHERE {unlinked} GROUP BY 1 ORDER BY 2 DESC""").fetchall():
        print(f"  unlinked work mentions: {n:>5,}  {reason}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reviews-dir", required=True, type=Path)
    ap.add_argument("--mentions-dir", required=True, type=Path)
    ap.add_argument("--db", required=True, type=Path)
    a = ap.parse_args()

    page_csv = (a.reviews_dir / "review_page.csv").as_posix()
    block_csv = (a.reviews_dir / "review_block.csv").as_posix()
    mention_csv = (a.mentions_dir / "review_mention.csv").as_posix()
    for f in (page_csv, block_csv, mention_csv):
        if not Path(f).exists():
            raise SystemExit(f"missing input: {f}")

    con = duckdb.connect(str(a.db))
    for t in DROP_ORDER:
        con.execute(f"DROP TABLE IF EXISTS {t}")

    con.execute(DDL_PAGE)
    con.execute(f"""
        INSERT INTO raw.review_page
        SELECT page_id, season, city, genre, nullif(printed_folio, ''),
               tailpiece_present, no_text, nullif(copy_artifacts, ''),
               reading_order_uncertain, n_blocks, n_chars
        FROM read_csv('{page_csv}', header=true, all_varchar=true)
    """)

    con.execute(DDL_BLOCK)
    con.execute(f"""
        INSERT INTO raw.review_block
        SELECT block_id, page_id, CAST(block_index AS INTEGER), block_type,
               nullif(enumerator, ''), nullif(figure_subtype, ''),
               CAST(nullif(caption_vertical, '') AS BOOLEAN),
               nullif(footnote_marker, ''), nullif(text, ''),
               nullif(caption_text, '')
        FROM read_csv('{block_csv}', header=true, all_varchar=true)
    """)

    con.execute(DDL_MENTION)
    # mention_id is assigned here rather than in the matcher: the CSV is a
    # report, this is the keyed store, and a stable key needs a stable order
    con.execute(f"""
        INSERT INTO entities.review_mention
        SELECT row_number() OVER (ORDER BY page_id, block_id,
                                  CAST(char_start AS INTEGER)) AS mention_id,
               block_id, page_id, season, city, mention_type,
               CAST(char_start AS INTEGER), CAST(char_end AS INTEGER),
               surface, nullif(normalised, ''), nullif(entity_id, ''),
               CAST(candidates_n AS INTEGER), nullif(candidate_ids, ''),
               link_method, link_confidence, nullif(evidence, ''),
               nullif(rank_reason, ''), NULL
        FROM read_csv('{mention_csv}', header=true, all_varchar=true)
    """)
    set_unlinked_reasons(con)

    # Words split across blocks (a page break, or a picture): the matcher read each such block on into the next one
    # (match_review_mentions.reading_text). Kept so the assertion and credit readers build the same reading text.
    cont_csv = (a.mentions_dir / "review_block_continuation.csv").as_posix()
    con.execute("DROP TABLE IF EXISTS entities.review_block_continuation")
    if Path(cont_csv).exists():
        con.execute(f"""
            CREATE TABLE entities.review_block_continuation AS
            SELECT block_id, next_block_id, continuation
            FROM read_csv('{cont_csv}', header=true, all_varchar=true)""")

    # The review text in research (RG 2026-11-04, research-layer review: "Yes, add the text"), so a reader can read the
    # passage every review_* row cites (page_id, block_id, printed_folio). The text is raw.review_block's, after
    # docs/eval/review_text_corrections.csv. copy_artifacts is left out (unreliable; see known_issues.md).
    # review_mention points at review_passage, which points at review_page: drop in that order
    con.execute("DROP TABLE IF EXISTS research.review_mention")
    con.execute("DROP TABLE IF EXISTS research.review_passage")
    con.execute("DROP TABLE IF EXISTS research.review_page")
    con.execute("CREATE SCHEMA IF NOT EXISTS research")
    con.execute("""
        CREATE TABLE research.review_page (
            page_id VARCHAR PRIMARY KEY, season VARCHAR, city VARCHAR, genre VARCHAR, printed_folio VARCHAR,
            reading_order_uncertain BOOLEAN, n_passages INTEGER
        )""")
    con.execute("""
        INSERT INTO research.review_page
        SELECT p.page_id, p.season, p.city, p.genre, p.printed_folio, p.reading_order_uncertain,
               (SELECT count(*) FROM raw.review_block b WHERE b.page_id = p.page_id)
        FROM raw.review_page p""")
    con.execute("""
        CREATE TABLE research.review_passage (
            block_id VARCHAR PRIMARY KEY, page_id VARCHAR REFERENCES research.review_page(page_id),
            block_index INTEGER, block_type VARCHAR, text VARCHAR, caption_text VARCHAR
        )""")
    con.execute("""
        INSERT INTO research.review_passage
        SELECT block_id, page_id, block_index, block_type, text, caption_text FROM raw.review_block""")

    # Every person, work, theater and role the review prose names (RG 2026-11-04, research-layer review: "Yes, add them"),
    # so "every passage that names X" is a research query. Typed link columns (person / work / theater / institution / role); the
    # matcher's scoring notes (normalised, evidence, rank_reason) stay in entities.review_mention.
    con.execute("DROP TABLE IF EXISTS research.review_mention")
    con.execute("""
        CREATE TABLE research.review_mention (
            mention_id INTEGER PRIMARY KEY,
            block_id VARCHAR REFERENCES research.review_passage(block_id),
            page_id VARCHAR, season VARCHAR, city VARCHAR,
            mention_type VARCHAR, char_start INTEGER, char_end INTEGER, surface VARCHAR,
            -- no REFERENCES to person / work / theater: build_research_model.py drops and rebuilds those, and DuckDB
            -- refuses to drop a table another table points at (the other review_* tables declare none either)
            person_id UUID, work_id UUID, theater_id UUID,
            institution VARCHAR, role_name VARCHAR,
            candidates_n INTEGER, candidate_ids VARCHAR,
            link_method VARCHAR, link_confidence VARCHAR, unlinked_reason VARCHAR
        )""")
    con.execute("""
        INSERT INTO research.review_mention
        SELECT m.mention_id, m.block_id, m.page_id, m.season, m.city, m.mention_type, m.char_start, m.char_end, m.surface,
               CASE WHEN m.mention_type = 'person' THEN try_cast(m.entity_id AS UUID) END,
               CASE WHEN m.mention_type = 'work' THEN try_cast(m.entity_id AS UUID) END,
               CASE WHEN m.mention_type = 'theater' AND m.entity_id NOT LIKE 'INST:%' THEN try_cast(m.entity_id AS UUID) END,
               CASE WHEN m.mention_type = 'theater' AND m.entity_id LIKE 'INST:%' THEN substr(m.entity_id, 6) END,
               CASE WHEN m.mention_type = 'role' THEN m.entity_id END,
               m.candidates_n, m.candidate_ids, m.link_method, m.link_confidence, m.unlinked_reason
        FROM entities.review_mention m""")

    for t in ("raw.review_page", "raw.review_block", "entities.review_mention",
              "research.review_page", "research.review_passage", "research.review_mention"):
        n = con.execute(f"SELECT count(*) FROM {t}").fetchone()[0]
        print(f"  {t:28s} {n:>8,} rows")

    # the FK DuckDB would not let us declare across schemas
    orphans = con.execute("""
        SELECT count(*) FROM entities.review_mention m
        LEFT JOIN raw.review_block b ON b.block_id = m.block_id
        WHERE b.block_id IS NULL
    """).fetchone()[0]
    if orphans:
        raise SystemExit(f"{orphans} mention(s) reference a missing block")
    print("  referential check: every mention resolves to a block")

    # the join this whole exercise exists to make possible
    linked = con.execute("""
        SELECT count(*) FROM entities.review_mention m
        JOIN research.person p ON p.person_id = m.entity_id
        WHERE m.mention_type = 'person'
    """).fetchone()[0]
    works = con.execute("""
        SELECT count(*) FROM entities.review_mention m
        JOIN research.work w ON w.work_id = m.entity_id
        WHERE m.mention_type = 'work'
    """).fetchone()[0]
    print(f"\n  person mentions joining research.person : {linked:,}")
    print(f"  work mentions joining research.work     : {works:,}")
    con.close()


if __name__ == "__main__":
    main()
