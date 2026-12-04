# Day 23 — Comparing Loss Functions

A NumPy exercise that calculates mean squared error and binary cross-entropy for two sets of predictions.

## Overview

The script compares how two common losses score a fixed set of binary labels and probability-like predictions.

## What I Learned

- Calculate mean squared error from residuals.
- Calculate binary cross-entropy for binary targets.
- Clip predicted values to avoid evaluating logarithms at zero.
- Compare losses across different prediction quality examples.

## What I Built

`main.py` defines three actual labels plus good and bad prediction arrays. It implements MSE and binary cross-entropy, clips probabilities using a small epsilon, prints both loss values for each prediction set, and reports whether the good predictions have a lower loss.

## Technical Concepts

- Residuals, squaring, and arithmetic means
- Binary cross-entropy and logarithms
- Probability clipping for numerical stability
- Vectorized array operations

## Technologies Used

- Python
- NumPy

## Project Structure

```text
Day-23-Loss-Function/
├── main.py
└── README.md
```

## How to Run

Install NumPy if needed, then run:

```bash
python -m pip install numpy
python main.py
```

## Results and Output

The program prints the two loss values for each fixed prediction array and boolean comparisons. It does not save output to a file.

## Key Takeaways

Different loss functions measure prediction error differently. Clipping avoids undefined logarithms, but the chosen epsilon and input probability assumptions should be explicit.

## Next Steps

Add tests for boundary probabilities, compare losses over more examples, and validate that inputs have matching shapes and valid target values.
