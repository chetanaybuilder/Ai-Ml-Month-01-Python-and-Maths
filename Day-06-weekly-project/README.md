# Day 06 — Study Tracker

A menu-driven terminal application for recording study sessions in JSON and summarizing study time.

## Overview

The weekly project combines the month's early Python topics in a small modular application. Users can add sessions, view saved records, and inspect total time and minutes grouped by subject.

## What I Learned

- Split an application into CLI, operations, storage, and statistics modules.
- Persist structured records with JSON and `pathlib`.
- Test file-backed behavior using temporary files and patched paths.
- Aggregate records by subject and calculate totals.

## What I Built

`main.py` provides the menu and input validation. The `trackers` package handles session operations, JSON storage, and summary calculations. Data is stored in `data/session.json`; its path is derived from the package location. The existing tests exercise adding, viewing, and summarizing records using temporary files.

The storage helper currently returns an empty list when the file is absent, invalid JSON, or an `OSError`; malformed stored data can therefore appear as an empty tracker rather than surfacing an error.

## Technical Architecture

```mermaid
flowchart LR
    U["User input"] --> CLI["main.py menu"]
    CLI --> OP["trackers/operation.py"]
    OP --> STORE["trackers/storage.py"]
    STORE --> JSON["data/session.json"]
    OP --> STATS["trackers/statistics.py"]
    STATS --> SUMMARY["Summary shown in the CLI"]
```

## Technical Concepts

- Modular Python package design
- JSON persistence and `pathlib.Path`
- Input conversion and validation
- Dictionaries, list aggregation, `unittest`, and mocking

## Technologies Used

- Python standard library (`json`, `pathlib`, `unittest`, and related modules)
- `requirements.txt` declares `pytest>=8.0.0`, but the application and existing tests do not import pytest; the documented `unittest` command does not require it.

## Project Structure

```text
Day-06-weekly-project/
├── data/session.json
├── tests/
│   ├── __init__.py
│   └── test_operation.py
├── trackers/
│   ├── __init__.py
│   ├── operation.py
│   ├── statistics.py
│   └── storage.py
├── main.py
├── requirements.txt
└── README.md
```

## How to Run

From this directory:

```bash
python main.py
```

The application and tests use the standard library, so no package installation is needed for these commands. Although the manifest declares pytest, the current tests use `unittest`. Run them with:

```bash
python -m unittest discover -s tests
```

## Results and Output

The application reads and writes `data/session.json`. The checked-in file contains example sessions; running the add-session workflow changes that data file.

## Key Takeaways

Separating persistence from the command-line interface makes the tracker easier to exercise in tests. File error behavior is part of the application contract and should be considered explicitly.

## Next Steps

Validate dates and non-negative durations, improve malformed-file reporting, and add tests for empty or invalid JSON.
