"""Stage 6: export the `research` schema -- the final, simplified,
directly-queryable layer (pipeline/build_research_model.py,
docs/entity_centric_model.md) -- to a standalone SQLite file for Datasette
(Datasette doesn't read DuckDB directly). Bridges through pandas rather
than DuckDB's sqlite extension -- that extension needs a network download
of a prebuilt binary per platform, which is a flaky external dependency
for something this project can do with a library already in use elsewhere
in the pipeline (build_excel_workbook.py).

This got simpler, not more complex, once the `research` schema landed
(exactly as docs/entity_centric_model.md predicted it would): every table
here is a straight copy, no query-time joins needed at all, because
`research.event`/`research.performance` already have their foreign keys
baked in. The working `entities` schema (crosswalks, review queues,
merge logs) is deliberately NOT exported here -- it's the pipeline's own
internal/audit layer, not the published research artifact. Anyone who
needs it can still query the DuckDB file directly.

Usage:
    python pipeline/build_datasette.py --db outputs/full_run/imperial_theaters.duckdb \
        --out outputs/full_run/research_dataset.sqlite
"""
from __future__ import annotations

import argparse
import sqlite3
import uuid
from pathlib import Path

import duckdb


def _stringify_uuids(df):
    # sqlite3 (via pandas' to_sql) can't bind Python's uuid.UUID objects --
    # DuckDB's UUID columns come back from fetch_df() as UUID instances,
    # not strings, unlike everywhere else in this pipeline where UUIDs are
    # str()'d immediately (see build_entities.py). Cast here instead of
    # pushing CAST(... AS VARCHAR) into every query above.
    for col in df.columns:
        if df[col].dtype == object and df[col].apply(lambda v: isinstance(v, uuid.UUID)).any():
            df[col] = df[col].apply(lambda v: str(v) if isinstance(v, uuid.UUID) else v)
    return df


def _dates_as_iso(df):
    # DuckDB DATE columns (person_appearance.printed_start_date, person_tenure.*_date/_printed) come back as datetime64,
    # which to_sql would write as '1889-04-20 00:00:00'; write 'YYYY-MM-DD' like event.date.
    for col in df.columns:
        if str(df[col].dtype).startswith("datetime64"):
            df[col] = df[col].dt.strftime("%Y-%m-%d").where(df[col].notna(), None)
    return df


TABLES = ["source_page", "theater", "work", "person", "event", "performance", "person_appearance", "person_tenure", "person_tenure_note",
          "service_period", "person_assignment", "role", "person_performance_tally", "set_design", "person_death",
          "production", "production_work", "production_credit", "production_date",
          "season_stat_check", "season_stat_line", "season_stat_footnote", "season_stat_gap", "season_stat_gap_event",
          "season_stat_page",
          "review_assertion", "review_solo", "review_credit",
          "review_dance", "review_dance_performer", "review_dance_composer",
          "review_page", "review_passage", "review_mention"]

# Explicit CREATE TABLE per table, PRIMARY KEY + FOREIGN KEY declared --
# pandas' to_sql(if_exists="replace") would otherwise create schema-less
# tables (no PK/FK at all), which works for browsing but loses Datasette's
# best feature: clean per-record URLs and automatic clickable links
# between related tables. to_sql(if_exists="append") below only does the
# INSERT, matching columns by name against the schema created here.
SCHEMAS = {
    "theater": """
        CREATE TABLE theater (
            theater_id TEXT PRIMARY KEY, canonical_name TEXT, city TEXT,
            active_from_season TEXT
        )""",
    "work": """
        CREATE TABLE work (
            work_id TEXT PRIMARY KEY, canonical_title TEXT, canonical_genre TEXT,
            appearance_count INTEGER, excerpt_of_work_id TEXT REFERENCES work(work_id),
            excerpt_note TEXT, genre_source TEXT, genre_note TEXT, title_note TEXT,
            work_source TEXT, source_note TEXT, entry_kind TEXT, art_form TEXT, art_form_basis TEXT
        )""",
    "person": """
        CREATE TABLE person (
            person_id TEXT PRIMARY KEY, display_name TEXT, canonical_family_name TEXT,
            canonical_first_name TEXT, canonical_patronymic TEXT, ordinal_suffix TEXT,
            first_attested_season TEXT, last_attested_season TEXT,
            wikidata_qid TEXT, wikidata_label TEXT, wikidata_description TEXT,
            person_source TEXT, wikidata_source TEXT
        )""",
    "event": """
        CREATE TABLE event (
            event_id TEXT PRIMARY KEY, theater_id TEXT REFERENCES theater(theater_id),
            season TEXT, city TEXT, date_verbatim TEXT, date_undate TEXT,
            date TEXT, date_confidence TEXT, date_correction_note TEXT, event_status TEXT,
            receipts_total_kopecks INTEGER, receipts_source TEXT,
            receipts_correction_note TEXT, printed_page_number TEXT,
            time_of_day TEXT, receipts_verbatim TEXT, annotation TEXT,
            is_benefit INTEGER, is_charity INTEGER, is_free INTEGER,
            is_student_performance INTEGER, is_reduced_price INTEGER,
            has_anthem INTEGER, n_works INTEGER, disciplines TEXT, companies TEXT, genre_families TEXT,
            page_id TEXT REFERENCES source_page(page_id)
        )""",
    "performance": """
        CREATE TABLE performance (
            performance_id TEXT PRIMARY KEY, event_id TEXT REFERENCES event(event_id),
            work_id TEXT REFERENCES work(work_id), performance_order TEXT,
            verbatim_title TEXT, verbatim_genre TEXT,
            discipline TEXT, discipline_basis TEXT, company TEXT, is_ceremonial INTEGER, includes_dance INTEGER,
            includes_dance_basis TEXT,
            performance_source TEXT, performance_source_note TEXT,
            genre_family TEXT, genre_family_basis TEXT
        )""",
    "person_appearance": """
        CREATE TABLE person_appearance (
            appearance_id TEXT PRIMARY KEY, person_id TEXT REFERENCES person(person_id),
            printed_family_name TEXT, printed_first_name TEXT, printed_patronymic TEXT,
            season TEXT, city TEXT, entity_type TEXT, institution TEXT,
            heading_path TEXT, "rank" TEXT, title TEXT, service_class TEXT,
            instrument TEXT, subject_taught TEXT, tenure_note_text TEXT,
            printed_start_date TEXT, printed_start_text TEXT, printed_service_periods INTEGER,
            credit_summary_text TEXT, source_file TEXT, scan_page INTEGER, printed_folio INTEGER,
            role_tally_exceeds_ballets INTEGER
        )""",
    # One row per run (person x list x city); city is null on 1,279 runs, so no composite key -- Datasette uses rowid.
    "person_tenure": """
        CREATE TABLE person_tenure (
            person_id TEXT REFERENCES person(person_id), list TEXT, city TEXT,
            first_season TEXT, last_season TEXT, seasons_dated INTEGER,
            tenure_start_date TEXT, tenure_start_year INTEGER, start_precision TEXT, basis TEXT,
            earliest_printed TEXT, latest_printed TEXT, printed_dates TEXT, slips_left_out TEXT,
            broken_service_printed INTEGER, later_period_start TEXT, several_entries_in_a_season INTEGER,
            ruling TEXT, date_changes TEXT, change_in_refresh_year INTEGER
        )""",
    # Printed leavings contradicted by later lists (docs/schema.md); one row per run with a discrepancy, rowid as key.
    "person_tenure_note": """
        CREATE TABLE person_tenure_note (
            person_id TEXT REFERENCES person(person_id), list TEXT, city TEXT,
            printed_leaving TEXT, printed_leaving_date TEXT, printed_in_seasons TEXT,
            research_reading TEXT, service_periods TEXT, discrepancy TEXT,
            corroboration_found TEXT, corroboration_wanted TEXT, decided TEXT
        )""",
    # One row per printed service period (person field audit rulings A3/A4/A6, docs/schema.md); rowid as key.
    "service_period": """
        CREATE TABLE service_period (
            appearance_id TEXT REFERENCES person_appearance(appearance_id), person_id TEXT REFERENCES person(person_id),
            season TEXT, list TEXT, city TEXT, period_order INTEGER,
            start_text TEXT, start_date TEXT, start_year INTEGER, start_month INTEGER, start_precision TEXT,
            end_text TEXT, end_date TEXT, end_year INTEGER, end_month INTEGER, end_precision TEXT,
            end_type TEXT, date_correction TEXT
        )""",
    # Temporary assignments printed in an entry (ruling A2b): never ends or splits the tenure; rowid as key.
    "person_assignment": """
        CREATE TABLE person_assignment (
            appearance_id TEXT REFERENCES person_appearance(appearance_id), person_id TEXT REFERENCES person(person_id),
            season TEXT, list TEXT, city TEXT, kind TEXT, destination TEXT,
            start_text TEXT, start_date TEXT, start_precision TEXT, end_text TEXT, end_date TEXT, end_precision TEXT,
            printed_line TEXT
        )""",
    # The tally line under a dancer's entry, one row per printed item (RG 2026-11-03, docs/schema.md).
    "person_performance_tally": """
        CREATE TABLE person_performance_tally (
            tally_id TEXT PRIMARY KEY,
            appearance_id TEXT REFERENCES person_appearance(appearance_id), person_id TEXT REFERENCES person(person_id),
            season TEXT, list TEXT, city TEXT, tally_order INTEGER, tally_kind TEXT,
            label TEXT, role_name TEXT, production_count INTEGER, times_text TEXT, times REAL, count_shared_with TEXT,
            work_id TEXT REFERENCES work(work_id), role_id TEXT REFERENCES role(role_id)
        )""",
    # One row per part of a work as the dancers' lists print it (role matching stage 4, RG 2026-12-22).
    "role": """
        CREATE TABLE role (
            role_id TEXT PRIMARY KEY, work_id TEXT REFERENCES work(work_id), display_name TEXT, display_tie INTEGER,
            printed_forms INTEGER, printings TEXT, credits INTEGER, dancers INTEGER, first_season TEXT, last_season TEXT,
            cities TEXT, joined_by_ruling INTEGER, ruling_uncertain INTEGER
        )""",
    # Every printed death of a person, one row per source: roster «†», obituary, review death notice (RG 2026-11-03).
    "person_death": """
        CREATE TABLE person_death (
            person_id TEXT REFERENCES person(person_id), source TEXT, season TEXT, printed_page TEXT, source_ref TEXT,
            printed_text TEXT, death_date TEXT, death_year INTEGER, death_precision TEXT
        )""",
    # New sets credited to a decorator, one row per set (RG 2026-11-03, docs/schema.md).
    "set_design": """
        CREATE TABLE set_design (
            set_id TEXT PRIMARY KEY, source TEXT,
            appearance_id TEXT REFERENCES person_appearance(appearance_id), person_id TEXT REFERENCES person(person_id),
            season TEXT, city TEXT, theater_printed TEXT, printed_page TEXT,
            work_printed TEXT, genre_printed TEXT, sets_for_work_printed INTEGER,
            act_scene_printed TEXT, set_name_printed TEXT, painted_jointly_with TEXT,
            work_id TEXT REFERENCES work(work_id)
        )""",
    "production": """
        CREATE TABLE production (
            production_id TEXT PRIMARY KEY, work_id TEXT REFERENCES work(work_id),
            season TEXT, city TEXT, list_title TEXT, list_number TEXT, is_premiere INTEGER,
            description_text TEXT, printed_total INTEGER, n_dates INTEGER,
            n_matched_works INTEGER, printed_page_number TEXT, source_file TEXT, work_basis TEXT
        )""",
    "production_work": """
        CREATE TABLE production_work (
            production_id TEXT REFERENCES production(production_id),
            work_id TEXT REFERENCES work(work_id), n_matched_dates INTEGER,
            PRIMARY KEY (production_id, work_id)
        )""",
    "production_credit": """
        CREATE TABLE production_credit (
            credit_id TEXT PRIMARY KEY, production_id TEXT REFERENCES production(production_id),
            person_id TEXT REFERENCES person(person_id), credit_order INTEGER,
            role_category TEXT, role_text TEXT, name_printed TEXT, honorific_printed TEXT,
            qualifier_printed TEXT, is_pseudonym INTEGER, identification_status TEXT
        )""",
    "source_page": """
        CREATE TABLE source_page (
            page_id TEXT PRIMARY KEY, source_kind TEXT, season TEXT, city TEXT, source_file TEXT,
            scan_page INTEGER, printed_page TEXT, note TEXT
        )""",
    "production_date": """
        CREATE TABLE production_date (
            production_date_id TEXT PRIMARY KEY, production_id TEXT REFERENCES production(production_id),
            date_order INTEGER, date TEXT, day_printed TEXT, month_printed TEXT, year_printed TEXT, note TEXT,
            outside_total INTEGER, year_printed_matches_season INTEGER, date_correction_note TEXT,
            event_id TEXT REFERENCES event(event_id), performance_id TEXT REFERENCES performance(performance_id),
            n_matched_events INTEGER, match_note TEXT
        )""",
    "season_stat_check": """
        CREATE TABLE season_stat_check (
            season TEXT, city TEXT, stats_format TEXT, stats_printed_page TEXT,
            printed_count INTEGER, printed_count_with_receipts INTEGER, printed_receipts_kopecks REAL,
            repertoire_events INTEGER, repertoire_days INTEGER, repertoire_events_with_receipts INTEGER,
            repertoire_receipts_kopecks INTEGER,
            repertoire_charity_text_events INTEGER, repertoire_charity_text_receipts_kopecks INTEGER,
            events_minus_printed INTEGER, days_minus_printed INTEGER,
            receipts_minus_printed_kopecks REAL,
            PRIMARY KEY (season, city)
        )""",
    "season_stat_line": """
        CREATE TABLE season_stat_line (
            season TEXT, city TEXT, line_no INTEGER, line_kind TEXT,
            category_verbatim TEXT, category TEXT, venue_verbatim TEXT,
            qualifier_verbatim TEXT, count INTEGER, receipts_verbatim TEXT,
            receipts_kopecks REAL, footnote_refs TEXT, note TEXT,
            PRIMARY KEY (season, city, line_no)
        )""",
    "season_stat_footnote": """
        CREATE TABLE season_stat_footnote (
            season TEXT, footnote_no INTEGER, city TEXT, text_verbatim TEXT, note TEXT,
            PRIMARY KEY (season, footnote_no)
        )""",
    "season_stat_gap": """
        CREATE TABLE season_stat_gap (
            gap_id TEXT PRIMARY KEY, season TEXT, city TEXT, category TEXT, theater TEXT,
            events_gap_text TEXT, events_gap INTEGER, receipts_gap_before_rub REAL, receipts_gap_now_rub REAL,
            outcome TEXT, event_ids_text TEXT, evidence TEXT, note TEXT, checked_by TEXT, checked_date TEXT,
            n_events_linked INTEGER
        )""",
    "season_stat_page": """
        CREATE TABLE season_stat_page (
            season TEXT PRIMARY KEY, source_file TEXT, printed_page TEXT, heading_verbatim TEXT,
            heading_footnote TEXT, format TEXT, note TEXT
        )""",
    "season_stat_gap_event": """
        CREATE TABLE season_stat_gap_event (
            gap_id TEXT REFERENCES season_stat_gap(gap_id), event_id TEXT REFERENCES event(event_id),
            PRIMARY KEY (gap_id, event_id)
        )""",
    # What a season review ASSERTS: this performer danced this role, in
    # this work, on this date. RG 2026-10-12: include it in the published
    # dataset. performer_person_id/work_id are nullable on purpose -- an
    # unresolved mention is still evidence (302 and 737 respectively are
    # unresolved). Checked for dangling references to person and work
    # before declaring the FKs: zero of each.
    # page_id/block_id point into the raw layer, which is NOT published,
    # so they stay plain columns -- citations back to the scan, not links.
    "review_page": """
        CREATE TABLE review_page (
            page_id TEXT PRIMARY KEY, season TEXT, city TEXT, genre TEXT, printed_folio TEXT,
            reading_order_uncertain INTEGER, n_passages INTEGER
        )""",
    "review_passage": """
        CREATE TABLE review_passage (
            block_id TEXT PRIMARY KEY, page_id TEXT REFERENCES review_page(page_id),
            block_index INTEGER, block_type TEXT, text TEXT, caption_text TEXT
        )""",
    "review_mention": """
        CREATE TABLE review_mention (
            mention_id INTEGER PRIMARY KEY, block_id TEXT REFERENCES review_passage(block_id),
            page_id TEXT, season TEXT, city TEXT, mention_type TEXT, char_start INTEGER, char_end INTEGER, surface TEXT,
            person_id TEXT REFERENCES person(person_id), work_id TEXT REFERENCES work(work_id),
            theater_id TEXT REFERENCES theater(theater_id), institution TEXT, role_name TEXT,
            candidates_n INTEGER, candidate_ids TEXT, link_method TEXT, link_confidence TEXT, unlinked_reason TEXT
        )""",
    "review_assertion": """
        CREATE TABLE review_assertion (
            assertion_id INTEGER PRIMARY KEY,
            page_id TEXT, block_id TEXT, season TEXT, city TEXT,
            printed_folio TEXT, date_undate TEXT,
            role_surface TEXT, performer_surface TEXT,
            performer_person_id TEXT REFERENCES person(person_id),
            performer_candidates_n INTEGER, performer_candidate_ids TEXT,
            link_method TEXT, grammar TEXT,
            work_surface TEXT, work_id TEXT REFERENCES work(work_id),
            work_source TEXT, event_id TEXT REFERENCES event(event_id), event_match_note TEXT,
            recall_scope TEXT, recalled_date TEXT, recalled_city TEXT, recalled_theatre TEXT,
            recalled_event_id TEXT REFERENCES event(event_id)
        )""",
    # Instrument solos named in the reviews (`на арфѣ — г. Омъ`), RG
    # 2026-10-22: their own kind of statement, not a cast role. Same shape
    # and nullable FKs as review_assertion; one row per player.
    # Dance numbers in the ballet reviews, one row per printed occurrence (RG
    # 2026-10-26); which occurrences are the same number is not decided here.
    "review_dance": """
        CREATE TABLE review_dance (
            dance_id INTEGER PRIMARY KEY,
            page_id TEXT, block_id TEXT, season TEXT, city TEXT,
            printed_folio TEXT, date_undate TEXT,
            dance_surface TEXT, printed_text TEXT, source TEXT,
            work_surface TEXT, work_id TEXT REFERENCES work(work_id),
            work_source TEXT, n_performers INTEGER,
            recall_scope TEXT, recalled_date TEXT, recalled_city TEXT, recalled_theatre TEXT,
            recalled_event_id TEXT REFERENCES event(event_id)
        )""",
    "review_dance_performer": """
        CREATE TABLE review_dance_performer (
            dance_id INTEGER REFERENCES review_dance(dance_id),
            position INTEGER,
            performer_surface TEXT,
            performer_person_id TEXT REFERENCES person(person_id),
            performer_candidates_n INTEGER, performer_candidate_ids TEXT,
            is_alternate INTEGER, link_method TEXT,
            PRIMARY KEY (dance_id, position)
        )""",
    "review_dance_composer": """
        CREATE TABLE review_dance_composer (
            dance_id INTEGER REFERENCES review_dance(dance_id),
            position INTEGER, role TEXT,
            name_surface TEXT,
            person_id TEXT REFERENCES person(person_id),
            person_candidates_n INTEGER, person_candidate_ids TEXT,
            printed_phrase TEXT,
            PRIMARY KEY (dance_id, position)
        )""",
    "review_solo": """
        CREATE TABLE review_solo (
            solo_id INTEGER PRIMARY KEY,
            page_id TEXT, block_id TEXT, season TEXT, city TEXT,
            printed_folio TEXT, date_undate TEXT,
            instrument_surface TEXT, performer_surface TEXT, printed_text TEXT,
            performer_person_id TEXT REFERENCES person(person_id),
            performer_candidates_n INTEGER, performer_candidate_ids TEXT,
            link_method TEXT,
            work_surface TEXT, work_id TEXT REFERENCES work(work_id),
            work_source TEXT,
            recall_scope TEXT, recalled_date TEXT, recalled_city TEXT, recalled_theatre TEXT,
            recalled_event_id TEXT REFERENCES event(event_id)
        )""",
    # Creator and craft credits read from the ballet reviews (RG 2026-10-26:
    # one table for music, authorship, libretto, source, staging and design,
    # craftspeople given the same attention as creators). Nullable FKs, as
    # review_assertion: a printed name with no person row is still evidence.
    "review_credit": """
        CREATE TABLE review_credit (
            credit_id INTEGER PRIMARY KEY,
            page_id TEXT, block_id TEXT, block_type TEXT, char_start INTEGER,
            season TEXT, city TEXT, printed_folio TEXT, date_undate TEXT,
            work_surface TEXT, work_id TEXT REFERENCES work(work_id),
            work_source TEXT, part_surface TEXT,
            role_category TEXT, role_text TEXT, printed_phrase TEXT,
            name_surface TEXT, initials TEXT,
            person_id TEXT REFERENCES person(person_id),
            person_candidates_n INTEGER, person_candidate_ids TEXT,
            link_method TEXT, mention_id INTEGER, is_anonymous INTEGER,
            context_flag TEXT, curator_note TEXT,
            recall_scope TEXT, recalled_date TEXT, recalled_city TEXT, recalled_theatre TEXT,
            recalled_event_id TEXT REFERENCES event(event_id)
        )""",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()

    con = duckdb.connect(str(args.db), read_only=True)

    # The SCHEMAS above are written by hand, so a column added to research.* in build_research_model.py without one
    # here used to fail mid-load -- after the old export had been deleted, leaving a half-built sqlite (2026-10-30:
    # person_appearance.printed_start_*). Compare first, and stop before touching the existing file.
    probe = sqlite3.connect(":memory:")
    mismatches = []
    for table in TABLES:
        probe.execute(SCHEMAS[table])
        export_cols = {r[1] for r in probe.execute(f"PRAGMA table_info({table})")}
        source_cols = {r[0] for r in con.execute(
            "SELECT column_name FROM information_schema.columns WHERE table_schema = 'research' AND table_name = ?",
            [table]).fetchall()}
        if source_cols and source_cols != export_cols:
            mismatches.append(f"  {table}: in research.{table} but not exported: {sorted(source_cols - export_cols)}; "
                              f"exported but not in research.{table}: {sorted(export_cols - source_cols)}")
    probe.close()
    if mismatches:
        raise SystemExit("SCHEMAS out of step with the research layer -- add the columns to SCHEMAS in this script; "
                         f"{args.out} left untouched:\n" + "\n".join(mismatches))

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.unlink(missing_ok=True)  # sqlite3 won't overwrite cleanly otherwise
    sqlite_con = sqlite3.connect(str(args.out))
    sqlite_con.execute("PRAGMA foreign_keys = OFF")  # load order isn't dependency-safe; enforce later if ever needed

    # theater/work/person first -- event/performance/person_appearance's
    # FK declarations reference them, and sqlite3 (even with foreign_keys
    # off) still validates the referenced table exists at CREATE TABLE time.
    ordered = ["theater", "work", "person"] + [t for t in TABLES if t not in ("theater", "work", "person")]
    for table in ordered:
        sqlite_con.execute(SCHEMAS[table])

    for table in TABLES:
        exists = con.execute(
            "SELECT 1 FROM information_schema.tables WHERE table_schema = 'research' AND table_name = ?",
            [table],
        ).fetchone()
        if not exists:
            # research.* is built by pipeline/build_research_model.py, a
            # separate script -- an empty sqlite table still gets created
            # above so the schema/relationships stay stable either way.
            print(f"{table}: 0 rows (research.{table} doesn't exist in the source db yet)")
            continue
        df = _dates_as_iso(_stringify_uuids(con.execute(f"SELECT * FROM research.{table}").fetch_df()))
        df.to_sql(table, sqlite_con, index=False, if_exists="append")
        print(f"{table}: {len(df)} rows")

    # The Repertoire-with-dancers views (build_research_model.build_dancer_views, RG 2026-10-29) are
    # DuckDB views; sqlite gets a snapshot of them taken now, so it is as current as this export.
    for view in ["events_with_dancers", "events_with_dancers_performance"]:
        if not con.execute("SELECT 1 FROM information_schema.tables WHERE table_schema = 'research' AND table_name = ?",
                           [view]).fetchone():
            print(f"{view}: skipped (research.{view} doesn't exist yet; rerun build_research_model.py)")
            continue
        df = _stringify_uuids(con.execute(f"SELECT * FROM research.{view}").fetch_df())
        df.to_sql(view, sqlite_con, index=False, if_exists="replace")
        print(f"{view}: {len(df)} rows")

    sqlite_con.commit()
    sqlite_con.close()
    con.close()
    print(f"\n{args.out} ready for Datasette")


if __name__ == "__main__":
    main()
