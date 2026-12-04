# Day 02 — Word Frequency Analyzer

A command-line text analyzer that normalizes a paragraph and reports how often each word appears.

## Overview

The script accepts one paragraph, removes ASCII punctuation, converts the remaining text to lowercase, and counts whitespace-separated tokens. Its purpose is to practice basic string processing and dictionary-based aggregation.

## What I Learned

- Normalize text before comparing tokens.
- Use `str.translate` with `str.maketrans` to remove punctuation.
- Accumulate counts in a dictionary and sort keys for stable presentation.

## What I Built

`text_analyzer.py` reads one input string, transforms it, builds a frequency dictionary, and prints the sorted word counts alongside total and unique word counts. Punctuation is removed rather than replaced with spaces, so tokens separated only by punctuation may be joined.

## Technical Concepts

- Standard-library `string.punctuation`
- String methods and translation tables
- `dict.get` for counter updates
- Sorting and formatted terminal output

## Technologies Used

- Python standard library: `string`

## Project Structure

```text
Day-02-Word-Frequency-Analyzer/
├── text_analyzer.py
└── README.md
```

## How to Run

```bash
python text_analyzer.py
```

No third-party packages are required.

## Results and Output

The program prompts for a paragraph and prints an alphabetical frequency report in the terminal. No result file is written.

## Key Takeaways

Text normalization choices affect token boundaries and therefore the counts. A simple analyzer should make those rules explicit.

## Next Steps

Consider preserving word boundaries when removing punctuation and adding an option to read text from a file.
