# Day 25 — Polynomial Regression and the Bias–Variance Tradeoff 🚀

<p align="center"><strong>Built by Chetanay Builder</strong></p>

A reproducible synthetic-data experiment comparing polynomial regression models of degrees 1, 3, and 15.

## Overview

The project explores how model complexity affects predictions on held-out data. It generates noisy samples from a quadratic relationship, trains three models, evaluates test-set mean squared error, and plots their fitted curves.

## What I Learned

- Generate a synthetic dataset with NumPy and fixed random seeds.
- Split data into training and test sets.
- Compose polynomial feature expansion and linear regression in a scikit-learn pipeline.
- Compare model predictions using mean squared error.

## What I Built

`main.py` creates 100 input values from -3 to 3 and sets the target to `x² + 3x + 5 + noise`, where the noise is sampled from a normal distribution with standard deviation 3. It uses an 80/20 split and fits degree-1, degree-3, and degree-15 polynomial pipelines. It evaluates each on the test set and saves a plot and MSE text file under `result/`.

## Technical Architecture

```mermaid
flowchart LR
    DATA["Seeded synthetic quadratic samples"] --> SPLIT["80/20 train/test split"]
    SPLIT --> MODELS["Fit degree 1, 3, and 15 pipelines"]
    MODELS --> SCORE["Calculate held-out MSE"]
    MODELS --> CURVES["Generate fitted curves"]
    SCORE --> MSE["result/mse_scores.txt"]
    CURVES --> PLOT["result/bias_variance_tradeoff.png"]
```

## Technical Concepts

- Polynomial feature expansion and linear regression
- Train/test split and held-out predictions
- Mean squared error
- Underfitting, overfitting, bias, and variance as model-selection concepts

## Technologies Used

- Python
- NumPy
- Matplotlib
- scikit-learn

## Project Structure

```text
Day-25-Ml-Fundamentals/
├── main.py
├── Requirement.txt
├── result/
│   ├── bias_variance_tradeoff.png
│   └── mse_scores.txt
└── README.md
```

## How to Run

From this directory:

```bash
python -m pip install -r Requirement.txt
python main.py
```

The script creates the `result/` directory if it is missing. Matplotlib also calls `plt.show()`, which may open a window depending on the environment.

## Results and Output

The checked-in `result/mse_scores.txt` reports test MSE values of **12.99** for degree 1, **5.42** for degree 3, and **13.39** for degree 15. The script also saves `bias_variance_tradeoff.png`. These are outputs from the checked-in run; different dependency versions may cause small numerical differences.

## Key Takeaways

The degree-3 model has the lowest recorded test MSE among the three models in this run. Increasing model complexity does not guarantee better generalization.

## Next Steps

Repeat the experiment across multiple random splits, compare training and test errors, and report variability rather than relying on one holdout split.
