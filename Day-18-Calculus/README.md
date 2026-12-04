# Day 18 — Analytical and Numerical Gradients

A NumPy gradient-checking exercise comparing a hand-derived gradient with a central finite-difference approximation.

## Overview

The project uses a two-variable quadratic function to show how partial derivatives form a gradient and how numerical approximations can help check a derivation.

## What I Learned

- Differentiate a multivariable function with respect to each coordinate.
- Approximate derivatives with the central-difference formula.
- Compare arrays using a numerical tolerance rather than exact equality.

## What I Built

`main.py` defines a scalar loss function, computes its analytical gradient, and estimates each gradient component by perturbing one input coordinate by `h=1e-5`. At the fixed point `[2.0, 3.0]`, it prints the loss, both gradients, and their absolute differences, then reports whether `np.allclose` passes.

## Technical Concepts

- Partial derivatives and gradient vectors
- Central finite differences
- Floating-point error and tolerance-based comparison
- NumPy arrays and coordinate-wise perturbations

## Technologies Used

- Python
- NumPy

## Project Structure

```text
Day-18-Calculus/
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

The script prints the analytical and estimated gradients, their difference, and a PASS/FAIL comparison. It does not write an artifact.

## Key Takeaways

Finite differences provide a practical check on gradient code, but the estimate depends on the step size and floating-point precision.

## Next Steps

Test several input points and step sizes, and add automated assertions so the gradient check can be run as a test.
