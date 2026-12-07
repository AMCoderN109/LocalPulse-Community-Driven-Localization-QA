# LocalPulse Community-Driven Localization QA (Prototype)

**Repository:** `https://github.com/AMCoderN109/LocalPulse-Community-Driven-Localization-QA.git`

## 1. Understand the Prototype:

LocalPulse is a bounded local Python and SQLite prototype for ingesting community localization feedback (`localpulse_verified_dataset.json`), storing records safely in SQLite (`localpulse.db`), and triaging posts into `objective`, `subjective`, or `uncertain` (with a human-review flag for disputed or ambiguous posts).

## 2. Set Up:

- **Requirements:** Python 3.10+ (uses only standard library modules: `json`, `sqlite3`, `pathlib`). No external packages or live web hosting required.

- **Sample & public sample data:** `localpulse_verified_dataset.json` is a bounded sample set of 5 verified public community posts (`real_001` through `real_005`) used strictly for local prototype testing and evaluation—not a live scraper or external user database.

- **Project files:**

  - `localpulse_prototype.py` — JSON loader, SQLite write-once ingestion (`PRIMARY KEY` / `INSERT OR IGNORE`), read-only query (`mode=ro`), triage classifier, and check runners.

  - `localpulse_verified_dataset.json` — Bounded verified sample dataset (`real_001` through `real_005`).

  - `notes.md` — Recorded terminal outputs and test notes.


## 3. Run the Prototype:

From the project root directory in your terminal:

```bash
python localpulse_prototype.py
```

## 4. Test Normal and Exception Paths:

- **Normal & duplicate check:** Run `python localpulse_prototype.py` twice and verify the second run skips duplicate `id`s (`inserted: 0, skipped duplicates: 5`) without overwriting stored posts.

- **Missing dataset check (`FileNotFoundError`):** Pass a missing JSON file path to `load_posts(...)` to verify a `FileNotFoundError` is raised.

- **Invalid record check (`ValueError`):** Pass a record missing `id` or `raw_text` to `ingest_posts(...)` to verify a `ValueError` is raised before writing to SQLite.

- **Recorded test proof:** See `notes.md` for saved terminal outputs covering exception handling, duplicate checks, and triage runs.

## 5. Evaluate the Output:

Compare the printed results against expected outputs:
- `real_001`, `real_002`, and `real_004` classify as `OBJECTIVE`.

- `real_003` classifies as `UNCERTAIN [HUMAN REVIEW]`.

- `real_005` classifies as `SUBJECTIVE`.

- Summary line reads: `objective: 3, subjective: 1, uncertain: 1, human_review: 1`.

- Full end-to-end terminal output is recorded in `notes.md`.

- **Limitations:** Uses rule/keyword matching on a bounded 5-record verified dataset rather than full language modeling or live scraping.