# Day 11 — Student Dataset Cleaner

A Pandas script that normalizes a small student CSV, handles invalid numeric values, and summarizes marks by class.

## Overview

The project demonstrates a basic data-cleaning workflow using the provided `messy_student.csv` file.

## What I Learned

- Load CSV data into a DataFrame.
- Normalize text fields and remove duplicate rows.
- Coerce invalid numeric values, mark out-of-range values as missing, and fill missing values.
- Group data and calculate aggregate statistics.

## What I Built

`main.py` strips whitespace from `Name` and `Class`, removes duplicate rows, converts `Marks` and `Attendance` to numeric values, treats values outside 0–100 as missing, and fills missing values with the respective column mean rounded to an integer. It prints the cleaned table and class-level marks statistics, then sorts by `Student_ID` and writes `cleaned_student.csv` in the current working directory.

The checked-in manifest also lists `python-dotenv`; the source does not use it.

## Technical Concepts

- Pandas DataFrames and CSV input/output
- String accessors and duplicate removal
- Numeric coercion, missing-value handling, and range checks
- `groupby` with multiple aggregations

## Technologies Used

- Python
- Pandas

## Project Structure

```text
Day-11-Pandas-Student-Dataset-Cleaner/
├── data/messy_student.csv
├── main.py
├── requirements.txt
└── README.md
```

## How to Run

From this directory:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Results and Output

The script prints the cleaned records and mark summaries, then creates or replaces `cleaned_student.csv`. The output file is not checked in; it is generated when the script runs.

## Key Takeaways

Cleaning choices such as mean imputation and a fixed 0–100 range are assumptions that should match the dataset's meaning. Pandas makes the transformations concise but does not choose those assumptions for you.

## Next Steps

Document missing-value counts before and after cleaning, validate the required columns, and write the cleaned output to an explicit path under a dedicated output directory.
