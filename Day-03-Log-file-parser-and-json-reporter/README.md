# Day 03 — Log File Parser and JSON Reporter

A small file-processing script that counts log severity markers and exports a JSON summary.

## Overview

This project reads the supplied `app.log`, counts lines containing `INFO`, `WARNING`, or `ERROR`, collects error lines, and serializes the summary to `summary.json`.

## What I Learned

- Read text files with an encoding and a context manager.
- Aggregate records with counters and lists.
- Serialize Python dictionaries as formatted JSON.
- Handle a missing input file with a targeted exception handler.

## What I Built

`main.py` reads all lines into memory with `readlines()`, checks each line for severity text, constructs a summary dictionary, and writes the result. The checks are substring-based and use an `if`/`elif` chain; a line containing multiple markers is counted only in the first matching category. Lines with no recognized marker still contribute to `Total_logs`.

The checked-in `summary.json` records 29 input lines, with 7 INFO, 3 WARNING, and 5 ERROR matches. The supplied log also has lines outside those three categories.

## Technical Concepts

- File I/O, context managers, and UTF-8
- Loops, conditional classification, and aggregation
- JSON serialization with indentation
- `FileNotFoundError` handling

## Technologies Used

- Python standard library: `json`

## Project Structure

```text
Day-03-Log-file-parser-and-json-reporter/
├── app.log
├── main.py
├── summary.json
└── README.md
```

## How to Run

Run from this directory so the relative input and output paths resolve:

```bash
python main.py
```

No third-party packages are required.

## Results and Output

Running the script writes or replaces `summary.json` in this directory. The checked-in report currently contains 29 total lines and severity counts of 7 INFO, 3 WARNING, and 5 ERROR; output reflects the supplied log file.

## Key Takeaways

Structured output makes simple log summaries reusable, but substring matching is not a full log-format parser and loading all lines is not constant-memory streaming.

## Next Steps

Parse a defined log format, classify each record once, and iterate over the file line by line if the input may be large.
