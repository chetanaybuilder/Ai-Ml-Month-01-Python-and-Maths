# Week 2 — Rest & Weekly Review

## Purpose

Day 14 is a scheduled break for recovery and review after the six project days from Day 8 through Day 13. It is not a new coding entry.

## What I Learned This Week

- **Day 8:** Use a generator to read log records incrementally, filter records, aggregate severities, and write JSON.
- **Day 9:** Wrap function calls with a decorator, preserve metadata, and track per-function state in a closure.
- **Day 10:** Apply NumPy vectorized operations and time them against Python list operations.
- **Day 11:** Clean CSV data with Pandas, normalize text, handle missing and out-of-range numeric values, and aggregate by group.
- **Day 12:** Build a bar chart and use `cProfile` and `timeit` for basic performance inspection.
- **Day 13:** Explore a sales dataset, compare one vectorized operation with a Python loop, and generate Matplotlib charts.

## What I Built This Week

- [Day 8 — Log File Streaming and Summary](../Day-08-Large-File-Streaming-Engine/README.md)
- [Day 9 — Smart Function Manager](../Day-09-Smart-Function-Manager/README.md)
- [Day 10 — Python Loops and NumPy Vectorization](../Day-10-Numpy-Vectorization-Benchmark/README.md)
- [Day 11 — Student Dataset Cleaner](../Day-11-Pandas-Student-Dataset-Cleaner/README.md)
- [Day 12 — Matplotlib and Basic Profiling](../Day-12-Matplotlib-Profiling/README.md)
- [Day 13 — Data Analysis and Vectorization Project](../Day-13-Weekly-Project/README.md)

## Weekly Technical Progress

The projects progress from modular file processing to scientific Python and basic data analysis. They introduce lazy iteration, decorators, array operations, tabular transformations, profiling, and visualization.

## Technical Difficulties and Limitations

The repository does not record personal difficulties from the week. The implementations do show two practical issues: Day 10's filtering timings compare different output forms, and Day 13 writes charts into a directory it does not create. Day 13 also performs analysis work during module import.

## Knowledge Consolidated

The week's work links efficient record processing with array and table transformations. It also distinguishes a timed operation from profiling a program and connects analysis steps to saved visual outputs.

## Concepts to Revisit and Practice

- Make the Day 10 filtering outputs equivalent before comparing elapsed times, and repeat measurements to account for noise.
- Create the Day 13 output directory explicitly and keep execution behind a main guard to avoid import-time work.
- Compare profiling a complete program with benchmarking one controlled operation.

## Next Week's Direction

Days 15–20 transition into text similarity, matrix-based regression, SVD/PCA, gradient verification, optimizers, and a PCA-plus-KNN face-classification experiment.
