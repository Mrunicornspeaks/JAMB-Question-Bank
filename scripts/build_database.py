#!/usr/bin/env python3
"""Build a SQLite question bank from the repository's JSON import manifest."""

import argparse
import json
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urldefrag


SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE question_groups (
    id TEXT PRIMARY KEY NOT NULL,
    kind TEXT NOT NULL,
    subject TEXT NOT NULL,
    context_text TEXT,
    source_url TEXT NOT NULL,
    source_pdf_page INTEGER,
    context_status TEXT NOT NULL CHECK (context_status IN ('embedded', 'source_only')),
    review_note TEXT,
    CHECK ((context_text IS NOT NULL) = (context_status = 'embedded'))
);

CREATE TABLE questions (
    id TEXT PRIMARY KEY NOT NULL,
    group_id TEXT REFERENCES question_groups(id),
    group_position INTEGER,
    subject TEXT NOT NULL,
    exam TEXT NOT NULL,
    year INTEGER,
    source_question_number INTEGER,
    topic TEXT,
    instruction TEXT,
    question TEXT NOT NULL,
    correct_answer TEXT,
    explanation TEXT,
    source_url TEXT NOT NULL,
    source_pdf_page INTEGER,
    source_context_id TEXT,
    source_record_json TEXT NOT NULL,
    CHECK ((group_id IS NULL AND group_position IS NULL)
        OR (group_id IS NOT NULL AND group_position IS NOT NULL AND group_position > 0)),
    UNIQUE (group_id, group_position)
);

CREATE INDEX questions_by_subject_year ON questions(subject, year, id);

CREATE TABLE question_options (
    question_id TEXT NOT NULL REFERENCES questions(id),
    label TEXT NOT NULL,
    option_text TEXT NOT NULL,
    PRIMARY KEY (question_id, label)
);
"""


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_questions(data_dir):
    manifest = read_json(data_dir / "manifest.json")
    questions = {}
    for subject in manifest["subjects"]:
        subject_count = 0
        for part in subject["json_parts"]:
            records = read_json(data_dir / part["path"])
            if len(records) != part["records"]:
                raise ValueError(f"Unexpected question count in {part['path']}")
            subject_count += len(records)
            for record in records:
                question_id = record["id"]
                if question_id in questions:
                    raise ValueError(f"Duplicate question ID: {question_id}")
                questions[question_id] = record
        if subject_count != subject["total_draft_records"]:
            raise ValueError(f"Unexpected question count for {subject['subject']}")
    if len(questions) != manifest["total_draft_records"]:
        raise ValueError("Question count differs from the manifest total")
    return questions


def question_number(record):
    return record.get("source_question_number", record.get("source_question_number_as_extracted"))


def insert_group(db, memberships, group_id, kind, records, source_url, text=None, note=None):
    subject = records[0]["subject"]
    if any(record["subject"] != subject for record in records):
        raise ValueError(f"Mixed subjects in group: {group_id}")
    pages = [record["source_pdf_page"] for record in records if record.get("source_pdf_page")]
    db.execute(
        "INSERT INTO question_groups VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (group_id, kind, subject, text, source_url, min(pages, default=None),
         "embedded" if text else "source_only", note),
    )
    for position, record in enumerate(records, 1):
        question_id = record["id"]
        if question_id in memberships:
            raise ValueError(f"Question belongs to multiple groups: {question_id}")
        memberships[question_id] = (group_id, position)


def insert_groups(db, data_dir, questions):
    passages = read_json(data_dir / "english" / "english_passages.json")
    passage_members = {}
    for record in questions.values():
        if record.get("passage_id"):
            passage_members.setdefault(record["passage_id"], []).append(record)
        elif record.get("requires_passage") or record.get("topic") == "Comprehension":
            raise ValueError(f"Missing passage ID: {record['id']}")

    if passages.keys() - passage_members.keys():
        raise ValueError("Passage catalog contains groups without questions")

    memberships = {}
    for passage_id, records in passage_members.items():
        records.sort(key=lambda record: (question_number(record) or 0, record["id"]))
        passage = passages.get(passage_id)
        if passage:
            if not set(passage["question_ids"]) <= {record["id"] for record in records}:
                raise ValueError(f"Passage catalog membership mismatch: {passage_id}")
            insert_group(db, memberships, passage_id, "passage", records,
                         passage["source_url"], passage["passage"])
        else:
            source_url = records[0]["passage_source_url"]
            insert_group(db, memberships, passage_id, "passage", records, source_url,
                         note="See the linked source PDF and preceding pages for passage text.")

    for group in read_json(data_dir / "shared_context_groups.json"):
        records = [questions[question_id] for question_id in group["question_ids"]]
        sources = {urldefrag(record["source_url"]).url for record in records}
        if len(records) < 2 or len(sources) != 1:
            raise ValueError(f"Invalid shared source group: {group['id']}")
        insert_group(db, memberships, group["id"], group["kind"], records,
                     sources.pop(), note=group["note"])
    return memberships


def build_database(db, data_dir):
    questions = read_questions(data_dir)
    db.executescript(SCHEMA)
    with db:
        memberships = insert_groups(db, data_dir, questions)
        for question_id, record in questions.items():
            group_id, position = memberships.get(question_id, (None, None))
            db.execute(
                "INSERT INTO questions VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (question_id, group_id, position, record["subject"], record["exam"],
                 record.get("year_as_labelled", record.get("year")), question_number(record),
                 record.get("topic"), record.get("instruction"), record["question"],
                 record.get("correct_answer"), record.get("explanation"), record["source_url"],
                 record.get("source_pdf_page"), record.get("source_context_id"),
                 json.dumps(record, ensure_ascii=False)),
            )
            db.executemany(
                "INSERT INTO question_options VALUES (?, ?, ?)",
                ((question_id, label, option) for label, option in record["options"].items()),
            )
    return len(questions), len(memberships)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Path for the new SQLite database")
    args = parser.parse_args()
    output = args.output.resolve()
    if output.exists():
        parser.error(f"Output already exists: {output}")
    data_dir = Path(__file__).resolve().parents[1] / "data"
    with TemporaryDirectory(dir=output.parent) as tmp:
        database_path = Path(tmp) / "questions.sqlite"
        with closing(sqlite3.connect(database_path)) as db:
            count, grouped = build_database(db, data_dir)
        output.hardlink_to(database_path)
    print(f"Imported {count:,} questions, including {grouped:,} linked to groups.")


if __name__ == "__main__":
    main()
