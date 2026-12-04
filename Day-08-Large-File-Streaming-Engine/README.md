# Day 08 — Log File Streaming and Summary

A standard-library example that reads log records lazily, counts severity levels, and writes a JSON report.

## Overview

The project separates reading, processing, and saving logs. Its generator yields one stripped line at a time, allowing the processor to work on an iterable without first collecting the full file.

## What I Learned

- Write and consume generator functions.
- Keep input, aggregation, and output responsibilities in separate modules.
- Filter blank/comment lines and aggregate categories.
- Serialize a summary dictionary as JSON.

## What I Built

`src/genrator.py` checks that the input path exists and yields its lines. `src/processor.py` ignores blank lines and lines beginning with `#`, counts remaining records, and recognizes `INFO`, `WARNING`, or `ERROR` among the first three whitespace-separated fields. `src/storage.py` writes the result. The filename `genrator.py` is the spelling used by the source and import.

## Technical Architecture

```mermaid
flowchart LR
    FILE["data/sample.log"] --> GEN["genrator.py<br/>yield lines"]
    GEN --> PROC["processor.py<br/>filter and count"]
    PROC --> STORE["storage.py<br/>serialize JSON"]
    STORE --> REPORT["report.json"]
```

## Technical Concepts

- Generator functions and lazy iteration
- File handling and `os.path.exists`
- Record filtering and counters
- JSON output and module boundaries

## Technologies Used

- Python standard library only

## Project Structure

```text
Day-08-Large-File-Streaming-Engine/
├── data/sample.log
├── src/
│   ├── genrator.py
│   ├── processor.py
│   └── storage.py
├── main.py
├── report.json
├── requirements.txt
└── README.md
```

## How to Run

From this directory:

```bash
python main.py
```

No third-party packages are required. The script uses paths relative to the current working directory.

## Results and Output

The checked-in `report.json` contains 30 recognized log records: 19 INFO, 6 WARNING, and 5 ERROR. Running the program overwrites `report.json` based on `data/sample.log`.

## Key Takeaways

Generators make it possible to process a file incrementally. The current processor recognizes a limited set of severities and searches only the first three fields.

## Next Steps

Use a parsed log format rather than positional token checks, and add tests for comments, blank lines, and unknown severities.
