# Contributing

This is a solo academic project submitted for CEN 4010 (Principles of Software
Engineering) at Florida Atlantic University. It is not open to outside code
contributions, and pull requests will not be merged.

## Reporting a Problem

If you find a bug or an inconsistency between this repository and its
documentation, please open a GitHub Issue describing:
- What you expected to happen
- What actually happened
- The exact command you ran, if applicable

## Local Setup (for reference)

This project has no external dependencies. See `README.md` for the full
setup, run, and test instructions. In short:

1. Clone the repository.
2. Make sure Python 3.10+ is installed.
3. Run `python localpulse_prototype.py` from the project root.

## Project Scope Constraints

This prototype intentionally uses only Python's standard library
(`json`, `sqlite3`, `pathlib`) to keep it fully offline and inspectable in a
single file. Any proposed change that would add an external dependency,
a live network call, or a hosted API is outside the current scope of this
project, as explained in the Solution Design Report.