# Day 19 — Comparing Optimization Algorithms

A NumPy implementation that compares several update rules while minimizing the Rosenbrock function.

## Overview

The script runs gradient descent, a stochastic-gradient variant, momentum, and Adam from the same initial point, then plots their loss histories.

## What I Learned

- Use gradients to update parameters iteratively.
- Apply momentum and Adam's moving averages and bias corrections.
- Compare optimization trajectories through loss curves.
- Recognize the effects of learning rate and stochasticity.

## What I Built

`main.py` defines the Rosenbrock objective and its gradient, then runs each method for 20,000 iterations with method-specific learning rates. The SGD branch samples one component of the objective's gradient at random. No random seed is set, so its trajectory can vary between runs. The script prints each final position and loss, then displays a logarithmic loss plot.

## Technical Concepts

- Non-convex objective functions
- Gradient descent and stochastic updates
- Momentum and Adam
- Learning rates, loss histories, and logarithmic plots

## Technologies Used

- Python
- NumPy
- Matplotlib

## Project Structure

```text
Day-19-Optimizers/
├── main.py
├── requirement.txt
└── README.md
```

## How to Run

From this directory, install the packages using the manifest's actual singular filename:

```bash
python -m pip install -r requirement.txt
python main.py
```

A Matplotlib window is opened to display the comparison.

## Results and Output

The run-specific final positions and losses are printed in the terminal, and the loss curves are shown interactively. The figure is not saved, and no fixed convergence result is claimed.

## Key Takeaways

Optimization behavior depends on the objective, update rule, learning rate, and initialization. A plot is useful for comparison but does not replace checking whether each method reached a meaningful solution.

## Next Steps

Seed and report the stochastic behavior, test multiple learning rates, and save reproducible experiment settings and plots.
