# Day 16 — Matrix Multiplication and Linear Regression

Two compact NumPy exercises: multiplying matrices and fitting a one-feature linear model with the normal equation.

## Overview

This folder connects matrix operations to a basic regression calculation. The examples use small, hard-coded arrays so the algebra is visible.

## What I Learned

- Apply matrix multiplication with NumPy.
- Build a design matrix with an intercept column.
- Solve the normal-equation system for linear-regression parameters.
- Use fitted parameters for predictions and calculate squared error.

## What I Built

`Project-01-Matrix-Multiplication/Matrix.py` multiplies two 2×2 matrices using `np.matmul`. `Project-02-Linear-Regression/Linear.py` constructs a two-column design matrix from five house-size observations, solves for coefficients using `np.linalg.solve(X.T @ X, X.T @ y)`, predicts on the same samples and on a 1,000-unit input, and sums squared residuals. The small regression example does not reserve a test set.

## Technical Concepts

- Matrix dimensions and matrix products
- Design matrices and intercept terms
- Normal equations and linear systems
- Predictions and squared residuals

## Technologies Used

- Python
- NumPy

The supplied `requirements.txt` also lists Pandas and Matplotlib; these two scripts import NumPy only.

## Project Structure

```text
Day-16-Matrix-and-Linear-Regression/
├── Project-01-Matrix-Multiplication/Matrix.py
├── Project-02-Linear-Regression/Linear.py
├── requirements.txt
└── README.md
```

## How to Run

From this directory:

```bash
python -m pip install -r requirements.txt
python Project-01-Matrix-Multiplication/Matrix.py
python Project-02-Linear-Regression/Linear.py
```

## Results and Output

The matrix script prints the matrix product. The regression script prints parameters, predictions, the estimated price for the hard-coded input, and total squared error. Outputs are printed to the terminal and are not saved.

## Key Takeaways

Linear regression can be expressed using matrix operations, but the normal equation requires a solvable system and the demonstration's in-sample error is not an estimate of generalization performance.

## Next Steps

Add shape and conditioning checks, separate training and evaluation data, and compare the normal equation with a gradient-based approach.
