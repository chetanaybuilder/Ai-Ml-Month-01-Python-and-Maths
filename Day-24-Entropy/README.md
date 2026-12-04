# Day 24 — Character Entropy and KL Divergence

A NumPy script that compares letter-frequency distributions from two user-provided text strings.

## Overview

The project converts English-letter counts into probability distributions, calculates Shannon entropy for each, and estimates the Kullback–Leibler divergence from the first distribution to the second.

## What I Learned

- Convert categorical counts into empirical probabilities.
- Calculate entropy using base-2 logarithms.
- Align two distributions with a shared vocabulary.
- Apply additive smoothing before a KL-divergence calculation.

## What I Built

`main.py` reads two inputs, lowercases them, and keeps only characters `a` through `z`. It builds a shared sorted character vocabulary, creates aligned NumPy count arrays, and computes each entropy while excluding zero-probability terms. For KL divergence it adds `alpha=0.01` to each count before normalization, then computes `KL(P || Q)`.

Inputs containing no English letters raise `ValueError`. The script is character-based; it does not analyze words or natural-language semantics.

## Technical Concepts

- Empirical probability distributions
- Shannon entropy in bits
- Kullback–Leibler divergence and directionality
- Additive smoothing and NumPy reductions

## Technologies Used

- Python
- NumPy

## Project Structure

```text
Day-24-Entropy/
├── main.py
└── README.md
```

## How to Run

```bash
python -m pip install numpy
python main.py
```

Enter two strings when prompted.

## Results and Output

The script prints the shared character set, both entropy values, and the smoothed KL divergence in bits. Results depend on the supplied inputs; no result file is generated.

## Key Takeaways

Entropy summarizes uncertainty within one distribution, while KL divergence compares two distributions and is asymmetric. The shared vocabulary and smoothing rule affect the comparison.

## Next Steps

Add tests for identical inputs, disjoint alphabets, and empty normalized input, and document the interpretation of divergence values.
