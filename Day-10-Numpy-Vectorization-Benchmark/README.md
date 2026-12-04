# Day 10 — Python Loops and NumPy Vectorization

A small timing exercise comparing selected Python list operations with NumPy array operations.

## Overview

The script applies arithmetic, filtering, and summation to one million integers and prints measured elapsed times. It illustrates the vectorized-array programming model rather than establishing a general performance claim.

## What I Learned

- Create NumPy arrays and apply operations element-wise.
- Use `time.perf_counter()` for elapsed-time measurements.
- Separate data-construction timings from the reported computation total.
- Interpret benchmarks in light of operation equivalence and measurement limits.

## What I Built

`main.py` compares addition, multiplication, squaring, filtering, and summation. It measures Python list construction and NumPy conversion separately, then sums operation timings to calculate a run-specific ratio.

The filtering comparison is not equivalent: Python builds a list of values greater than 50, while NumPy creates a boolean mask. The script also performs a single timing pass, so results vary with machine and runtime conditions.

## Technical Concepts

- NumPy arrays and vectorized arithmetic
- Boolean comparisons and reductions
- Timing with a monotonic performance counter
- Benchmark setup and interpretation

## Technologies Used

- Python standard library: `time`
- NumPy

## Project Structure

```text
Day-10-Numpy-Vectorization-Benchmark/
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

The script prints timing rows and a computation-only comparison to the terminal. It does not save benchmark results; no fixed speedup is claimed because measurements depend on the execution environment.

## Key Takeaways

Vectorized expressions can reduce Python-level looping, but a useful benchmark must compare equivalent work, control measurement noise, and report setup costs clearly.

## Next Steps

Make the filtering outputs equivalent, repeat measurements and report robust summaries, and include memory use if comparing data representations.
