# Day 12 — Matplotlib and Basic Profiling

A script that charts supplied subject scores, profiles a summation, and times repeated executions.

## Overview

This project combines simple file parsing, a bar chart, Python's `cProfile`/`pstats`, and the `timeit` module.

## What I Learned

- Read comma-separated records from a text file.
- Build and save a Matplotlib figure using the axes API.
- Capture a profiling report and sort statistics by cumulative time.
- Benchmark a callable over repeated runs with `timeit`.

## What I Built

`main.py` reads `data/data.txt` into subject and mark lists, saves a bar chart as `chart.png`, and displays it. It then profiles `sum(marks)`, writes `profile.prof`, times 1,000 calls to the same operation, and prints the total and elapsed time.

## Technical Concepts

- Text-file parsing and integer conversion
- Matplotlib figures, axes, labels, and saved images
- `cProfile.Profile` and `pstats.Stats`
- Repeated timing with `timeit`

## Technologies Used

- Python standard library: `cProfile`, `pstats`, `timeit`
- Matplotlib

## Project Structure

```text
Day-12-Matplotlib-Profiling/
├── data/data.txt
├── main.py
├── req.txt
└── README.md
```

## How to Run

Run from this directory so `data/data.txt` resolves:

```bash
python -m pip install -r req.txt
python main.py
```

The script opens a Matplotlib window; use a graphical environment to view it.

## Results and Output

At runtime, the program writes `chart.png` and `profile.prof` in the current directory and prints timing information. Those generated files are not included in the repository.

## Key Takeaways

Profiling and benchmarking answer different questions: the profiler records call statistics, while `timeit` measures repeated execution of a chosen operation. The measured result is environment-dependent.

## Next Steps

Profile the complete data-processing workflow, compare representative workloads, and ensure the chart display behavior suits headless environments.
