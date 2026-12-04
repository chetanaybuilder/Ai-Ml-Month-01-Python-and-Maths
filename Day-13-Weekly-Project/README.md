# Day 13 — Data Analysis and Vectorization Project

A small multi-script study combining Pandas revenue analysis, a Python-versus-NumPy timing exercise, and Matplotlib charts.

## Overview

This weekly project applies the data-handling and numerical-computing topics from the preceding days to a sample sales dataset and a large integer sequence.

## What I Learned

- Inspect DataFrame dimensions, dtypes, missing values, duplicates, and summary statistics.
- Parse dates, normalize a text column, and aggregate revenue by product.
- Compare a Python loop with a NumPy vectorized operation.
- Separate analysis, timing, and visualization code into modules.

## What I Built

`analysis.py` loads `data/dataset.csv` and computes exploratory and product revenue operations. `vectorization.py` measures a Python loop and NumPy multiplication over one million integers and prints a run-specific ratio. `visualization.py` creates product-revenue and timing bar charts. `main.py` prints a compact analysis report and imports the other modules.

The visualization module saves files under `charts/` but does not create that directory. A fresh checkout therefore needs the directory created before running `main.py`. The benchmark is a single run, not a controlled performance study.

## Technical Architecture

```mermaid
flowchart LR
    CSV["data/dataset.csv"] --> ANALYSIS["analysis.py<br/>Pandas summaries"]
    DATA["One million integers"] --> TIMING["vectorization.py<br/>Python and NumPy timing"]
    ANALYSIS --> VIS["visualization.py<br/>Matplotlib charts"]
    TIMING --> VIS
    VIS --> OUT["charts/*.png"]
    MAIN["main.py"] --> ANALYSIS
    MAIN --> TIMING
    MAIN --> VIS
```

## Technical Concepts

- Pandas inspection, datetime conversion, `groupby`, and `agg`
- NumPy arrays and element-wise operations
- Timing with `time.perf_counter`
- Matplotlib bar charts and module-level execution

## Technologies Used

- Python
- Pandas, NumPy, Matplotlib

## Project Structure

```text
Day-13-Weekly-Project/
├── data/dataset.csv
├── analysis.py
├── main.py
├── vectorization.py
├── visualization.py
├── requirements.txt
└── README.md
```

## How to Run

From this directory:

```bash
python -m pip install -r requirements.txt
python -c "from pathlib import Path; Path('charts').mkdir(exist_ok=True)"
python main.py
```

The visualization code calls `plt.show()`, so a graphical environment may be required.

## Results and Output

`main.py` prints a dataset preview, shape, missing-value counts, and product revenue aggregates. The visualization module writes `charts/revenue_by_product.png` and `charts/vectorization_benchmark.png`; these charts are generated at runtime and are not present in the repository.

## Key Takeaways

Separating analysis code into modules improves organization, but importing a module that performs work at import time also triggers its benchmark and plotting side effects.

## Next Steps

Move executable work behind functions or a `main` guard, create output paths in the code, and make benchmark inputs and repeated runs consistent.
