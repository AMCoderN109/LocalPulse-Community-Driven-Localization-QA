## Exception Path #1:

```text
Traceback (most recent call last):
  File "C:\Users\Amelia\Desktop\VSCode Projects\LocalPulse-Community-Driven-Localization-QA\localpulse_prototype.py", line 32, in <module>
    run_load_check("does_not_exist.json")
    ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\Amelia\Desktop\VSCode Projects\LocalPulse-Community-Driven-Localization-QA\localpulse_prototype.py", line 21, in run_load_check
    posts = load_posts(json_path)
  File "C:\Users\Amelia\Desktop\VSCode Projects\LocalPulse-Community-Driven-Localization-QA\localpulse_prototype.py", line 9, in load_posts
    raise FileNotFoundError(f"Dataset file not found: {path}")
FileNotFoundError: Dataset file not found: does_not_exist.json
```

## Phase 1 Run Check Terminal Output Results:

```text
Run 1 -> inserted: 5, skipped duplicates: 0
Run 2 -> inserted: 0, skipped duplicates: 5
Read-only check -> 5 records in 'localpulse.db':
  - [real_001] Rune Factory: Guardians of Azuma (Reddit)
  - [real_002] Disgaea 7: Vows of the Virtueless (Steam Discussion)
  - [real_003] Where Winds Meet (Steam Discussion)
  - [real_004] Collar×Malice (Blog)
  - [real_005] Drakengard 3 (character: Zero) (Reddit)
```

## Phase 1 and Triage Check Terminal Output Results:

```text
Run 1 -> inserted: 0, skipped duplicates: 5
Run 2 -> inserted: 0, skipped duplicates: 5
Read-only check -> 5 records in 'localpulse.db':
  - [real_001] Rune Factory: Guardians of Azuma (Reddit)
  - [real_002] Disgaea 7: Vows of the Virtueless (Steam Discussion)
  - [real_003] Where Winds Meet (Steam Discussion)
  - [real_004] Collar×Malice (Blog)
  - [real_005] Drakengard 3 (character: Zero) (Reddit)

Triage check on 5 stored posts:
  - [real_001] -> OBJECTIVE: Reports concrete factual, translation, UI, or data discrepancies.
  - [real_002] -> OBJECTIVE: Reports concrete factual, translation, UI, or data discrepancies.
  - [real_003] -> UNCERTAIN [HUMAN REVIEW]: Contains conflicting or disputed interpretation; flag for human review.
  - [real_004] -> OBJECTIVE: Reports concrete factual, translation, UI, or data discrepancies.
  - [real_005] -> SUBJECTIVE: Focuses on tone, character voice, or stylistic preference rather than factual error.
```