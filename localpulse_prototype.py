import json
import sqlite3
from pathlib import Path


def load_posts(json_path: str) -> list[dict]:
    path = Path(json_path)

    if not path.exists():
        raise FileNotFoundError(f"Dataset file not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Expected top-level JSON structure to be a list of posts.")

    return data


def init_db(db_path: str) -> None:
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS posts (
                id TEXT PRIMARY KEY,
                source TEXT NOT NULL,
                game TEXT NOT NULL,
                timestamp TEXT,
                author TEXT,
                game_genre TEXT,
                raw_text TEXT NOT NULL,
                url TEXT
            )
            """
        )
        conn.commit()


def ingest_posts(posts: list[dict], db_path: str) -> tuple[int, int]:
    init_db(db_path)
    inserted = 0
    skipped_duplicates = 0

    with sqlite3.connect(db_path) as conn:
        for post in posts:
            post_id = post.get("id")
            raw_text = post.get("raw_text")

            if not post_id or not raw_text:
                raise ValueError(f"Post missing required 'id' or 'raw_text': {post}")

            cursor = conn.execute(
                """
                INSERT OR IGNORE INTO posts (
                    id, source, game, timestamp, author, game_genre, raw_text, url
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    post_id,
                    post.get("source", "Unknown"),
                    post.get("game", "Unknown"),
                    post.get("timestamp"),
                    post.get("author"),
                    post.get("game_genre"),
                    raw_text,
                    post.get("url"),
                ),
            )
            if cursor.rowcount == 1:
                inserted += 1
            else:
                skipped_duplicates += 1

        conn.commit()

    return inserted, skipped_duplicates


def fetch_posts(db_path: str) -> list[dict]:
    path = Path(db_path)
    if not path.exists():
        raise FileNotFoundError(f"Database file not found: {path}")

    uri = f"{path.resolve().as_uri()}?mode=ro"
    with sqlite3.connect(uri, uri=True) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT id, source, game, timestamp, author, game_genre, raw_text, url
            FROM posts
            ORDER BY id ASC
            """
        ).fetchall()

    return [dict(row) for row in rows]


def classify_post(post: dict) -> tuple[str, str, bool]:
    text = f"{post.get('raw_text', '')}".lower()

    # Check disputed / mixed / ambiguous signals first so they get human review
    uncertain_signals = [
        "disputed",
        "intentional choice",
        "uncertain",
        "ambiguous",
        "mixed",
    ]
    if any(signal in text for signal in uncertain_signals):
        return (
            "uncertain",
            "Contains conflicting or disputed interpretation; flag for human review.",
            True,
        )

    # Check subjective tone / voice / style signals
    subjective_signals = [
        "subjective",
        "tone/personality",
        "character voice",
        "prefer",
        "personally",
        "feels like",
        "sounds more",
    ]
    if any(signal in text for signal in subjective_signals):
        return (
            "subjective",
            "Focuses on tone, character voice, or stylistic preference rather than factual error.",
            False,
        )

    # Check clear factual / localization accuracy signals
    objective_signals = [
        "mistranslation",
        "wrong stat",
        "wrong value",
        "wrong item names",
        "qa/qc failures",
        "factual date error",
        "mistranslated",
        "localization issue",
    ]
    if any(signal in text for signal in objective_signals):
        return (
            "objective",
            "Reports concrete factual, translation, UI, or data discrepancies.",
            False,
        )

    return (
        "uncertain",
        "No strong objective or subjective rule matched; flag for human review.",
        True,
    )


def store_and_summarize_triage(posts: list[dict], db_path: str) -> dict[str, int]:
    counts = {"objective": 0, "subjective": 0, "uncertain": 0, "human_review": 0}

    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS triage_results (
                post_id TEXT PRIMARY KEY,
                category TEXT NOT NULL,
                reason TEXT NOT NULL,
                needs_human_review INTEGER NOT NULL,
                FOREIGN KEY (post_id) REFERENCES posts (id)
            )
            """
        )

        for post in posts:
            category, reason, needs_review = classify_post(post)
            counts[category] += 1
            if needs_review:
                counts["human_review"] += 1

            conn.execute(
                """
                INSERT OR IGNORE INTO triage_results (
                    post_id, category, reason, needs_human_review
                ) VALUES (?, ?, ?, ?)
                """,
                (post["id"], category, reason, 1 if needs_review else 0),
            )

        conn.commit()

    return counts


# Test function to verify that the JSON loading works correctly and that the posts are structured as expected. 
# This function is not part of the main application logic but can be used for debugging and validation purposes.
"""
def run_load_check(json_path: str) -> None:
    posts = load_posts(json_path)
    print(f"Loaded {len(posts)} posts successfully.")
    for post in posts:
        post_id = post.get("id", "MISSING_ID")
        game = post.get("game", "MISSING_GAME")
        source = post.get("source", "MISSING_SOURCE")
        text_preview = post.get("raw_text", "")[:70]
        print(f"  - [{post_id}] ({source}) {game}: {text_preview}...")


if __name__ == "__main__":
    run_load_check("localpulse_verified_dataset.json")

"""


# Phase 1 Check: This function runs a two-phase check to verify the ingestion of posts into the SQLite database.
"""
def run_phase1_check(json_path: str, db_path: str) -> None:
    posts = load_posts(json_path)

    first_inserted, first_skipped = ingest_posts(posts, db_path)
    print(f"Run 1 -> inserted: {first_inserted}, skipped duplicates: {first_skipped}")

    second_inserted, second_skipped = ingest_posts(posts, db_path)
    print(f"Run 2 -> inserted: {second_inserted}, skipped duplicates: {second_skipped}")

    stored_posts = fetch_posts(db_path)
    print(f"Read-only check -> {len(stored_posts)} records in '{db_path}':")
    for item in stored_posts:
        print(f"  - [{item['id']}] {item['game']} ({item['source']})")


if __name__ == "__main__":
    run_phase1_check("localpulse_verified_dataset.json", "localpulse.db")

"""

def run_phase1_check(json_path: str, db_path: str) -> None:
    posts = load_posts(json_path)

    first_inserted, first_skipped = ingest_posts(posts, db_path)
    print(f"Run 1 -> inserted: {first_inserted}, skipped duplicates: {first_skipped}")

    second_inserted, second_skipped = ingest_posts(posts, db_path)
    print(f"Run 2 -> inserted: {second_inserted}, skipped duplicates: {second_skipped}")

    stored_posts = fetch_posts(db_path)
    print(f"Read-only check -> {len(stored_posts)} records in '{db_path}':")
    for item in stored_posts:
        print(f"  - [{item['id']}] {item['game']} ({item['source']})")


# Triage Check: This function classifies each post in the database and flags those that require human review.
def run_triage_check(db_path: str) -> None:
    stored_posts = fetch_posts(db_path)
    counts = store_and_summarize_triage(stored_posts, db_path)

    print(f"\nTriage check on {len(stored_posts)} stored posts:")
    for post in stored_posts:
        category, reason, needs_review = classify_post(post)
        review_flag = " [HUMAN REVIEW]" if needs_review else ""
        print(f"  - [{post['id']}] -> {category.upper()}{review_flag}: {reason}")

    print(
        "\nSummary -> "
        f"objective: {counts['objective']}, "
        f"subjective: {counts['subjective']}, "
        f"uncertain: {counts['uncertain']}, "
        f"human_review: {counts['human_review']}"
    )

if __name__ == "__main__":
    run_phase1_check("localpulse_verified_dataset.json", "localpulse.db")
run_triage_check("localpulse.db")