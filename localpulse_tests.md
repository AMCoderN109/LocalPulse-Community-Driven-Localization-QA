# LocalPulse Prototype — Test Cases

This file lists every test case run against the LocalPulse prototype, what
each one checks, and the result. Raw terminal output for each case is
recorded in `notes.md`.

All tests were run manually against `localpulse_prototype.py` using the
bounded 5-record dataset in `localpulse_verified_dataset.json`.

## Test Matrix

| Test | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Normal ingestion | `localpulse_verified_dataset.json` (5 records), first run | 5 inserted, 0 skipped | 5 inserted, 0 skipped | Pass |
| Duplicate prevention | Same dataset, second run | 0 inserted, 5 skipped | 0 inserted, 5 skipped | Pass |
| Read-only retrieval | `fetch_posts()` against the populated DB | 5 records returned, no write performed | 5 records returned | Pass |
| Objective classification | `real_001`, `real_002`, `real_004` | OBJECTIVE | OBJECTIVE (all three) | Pass |
| Uncertain/disputed classification | `real_003` (a disputed Steam thread) | UNCERTAIN, flagged for human review | UNCERTAIN [HUMAN REVIEW] | Pass |
| Subjective classification | `real_005` (a tone/personality debate) | SUBJECTIVE | SUBJECTIVE | Pass |
| Missing-file exception | `load_posts("does_not_exist.json")` | `FileNotFoundError` | `FileNotFoundError: Dataset file not found: does_not_exist.json` | Pass |
| Missing-field exception | `ingest_posts([{"id": "bad_001", "game": "Test Game", "source": "Reddit"}], ...)` | `ValueError` | `ValueError: Post missing required 'id' or 'raw_text'...` | Pass |

## How to Re-Run These Tests Yourself

1. **Normal ingestion + duplicate prevention:** run `python localpulse_prototype.py` twice in a row from the project root. The first run should report `inserted: 5, skipped duplicates: 0`; the second should report `inserted: 0, skipped duplicates: 5`.
2. **Read-only retrieval + classification results:** the same run prints the read-only check and the per-record classification (OBJECTIVE / SUBJECTIVE / UNCERTAIN) straight to the terminal — no separate command needed.
3. **Missing-file exception:** in a Python shell, run `load_posts("does_not_exist.json")` and confirm it raises `FileNotFoundError`.
4. **Missing-field exception:** in a Python shell, run `ingest_posts([{"id": "bad_001", "game": "Test Game", "source": "Reddit"}], ...)` (a record with no `raw_text`) and confirm it raises `ValueError` before anything is written to the database.

## What This Does Not Cover

This is manual, scripted validation against a bounded 5-record dataset — not
an automated test suite (no `pytest` or `unittest` file exists in this
repository), and not a measure of classification accuracy against
human-reviewed judgment. See the Solution Design Report, Section 6, for the
full validation evidence and known limitations.