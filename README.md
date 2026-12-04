# AI/ML Month 01 — Python, Mathematics, and Machine Learning Foundations

**A code-backed learning portfolio covering Python programming, scientific computing, mathematical foundations, and introductory machine-learning experiments.**

## Overview

This repository records a month-long sequence of small, runnable projects. It starts with command-line programs and core Python structures, progresses through modular applications and data analysis, and then connects linear algebra, calculus, probability, and optimization to introductory machine-learning workflows.

The documentation describes the implementations present in each day folder. It distinguishes stored outputs from results generated at runtime and notes limitations where they affect the project description. This is a learning portfolio, not a production ML package.

## Learning Objectives

- Build confidence with Python control flow, functions, classes, modules, files, and tests.
- Use NumPy, Pandas, and Matplotlib for numerical work, tabular data, and visualization.
- Explore matrix operations, regression, dimensionality reduction, derivatives, optimization, entropy, and loss.
- Implement small examples that connect mathematical concepts to ML workflows.
- Practice clear project structure, reproducible commands, and evidence-based documentation.

## Technology Stack

Technologies below appear in the repository's code or tests. Dependencies are declared per project where applicable; there is no shared root environment or root dependency manifest.

- **Python** and its standard library: file I/O, JSON, `pathlib`, `unittest`, `cProfile`, and related modules.
- **NumPy** for arrays, matrix operations, vectorized calculations, and mathematical functions.
- **Pandas** for CSV-based data exploration and cleaning.
- **Matplotlib** for charts and experiment visualizations.
- **scikit-learn** for TF-IDF, PCA, regression, train/test splitting, and KNN.
- **pytest** for the calculator package tests.

## Day-by-Day Navigation

| Day | Entry | Verified focus |
|---:|---|---|
| 01 | [Number Guessing Game](Day-01-Number-guessing-game/README.md) | CLI input, validation, random values, and loop control |
| 02 | [Word Frequency Analyzer](Day-02-Word-Frequency-Analyzer/README.md) | Text normalization and dictionary-based counting |
| 03 | [Log File Parser and JSON Reporter](Day-03-Log-file-parser-and-json-reporter/README.md) | Log marker counts and JSON serialization |
| 04 | [Bank Account Management with OOP](Day-04-Bank-Account-Management-OOP/README.md) | Class state, validation, and special methods |
| 05 | [Calculator Package and Tests](Day-05-Python-Modules-Packages-Testing/README.md) | Package structure, function dispatch, and pytest |
| 06 | [Study Tracker](Day-06-weekly-project/README.md) | Modular CLI, JSON persistence, statistics, and unit tests |
| 07 | [Week 1 Rest and Review](Day-07-rest-day/README.md) | Recovery and consolidation; no new implementation |
| 08 | [Log File Streaming and Summary](Day-08-Large-File-Streaming-Engine/README.md) | Generator-based reading and severity aggregation |
| 09 | [Smart Function Manager](Day-09-Smart-Function-Manager/README.md) | Decorators, closures, and call monitoring |
| 10 | [Python Loops and NumPy Vectorization](Day-10-Numpy-Vectorization-Benchmark/README.md) | Array operations and a timing exercise |
| 11 | [Student Dataset Cleaner](Day-11-Pandas-Student-Dataset-Cleaner/README.md) | CSV cleaning and grouped summaries with Pandas |
| 12 | [Matplotlib and Basic Profiling](Day-12-Matplotlib-Profiling/README.md) | Bar-chart output, `cProfile`, and `timeit` |
| 13 | [Data Analysis and Vectorization Project](Day-13-Weekly-Project/README.md) | Sales analysis, a loop/array timing exercise, and charts |
| 14 | [Week 2 Rest and Review](Day-14-Rest-Day/README.md) | Recovery and review of Days 8–13 |
| 15 | [TF-IDF and Cosine-Similarity Search](Day-15-Cosine-Similarity-Search-Engine/README.md) | Text vectors and similarity ranking |
| 16 | [Matrix Multiplication and Linear Regression](Day-16-Matrix-and-Linear-Regression/README.md) | Matrix products and a normal-equation example |
| 17 | [SVD and PCA](Day-17-Sdv-Pca/README.md) | Low-rank image reconstruction and feature reduction |
| 18 | [Analytical and Numerical Gradients](Day-18-Calculus/README.md) | Partial derivatives and finite-difference checking |
| 19 | [Comparing Optimization Algorithms](Day-19-Optimizers/README.md) | Gradient descent variants on the Rosenbrock function |
| 20 | [Eigenfaces: PCA and KNN](Day-20-Weekly-project/README.md) | PCA-based dimensionality reduction and face classification |
| 21 | [Week 3 Rest and Review](Day-21-Rest/README.md) | Recovery and review of Days 15–20 |
| 22 | [Naive Bayes Spam Classification Example](Day-22-Naive-Bay-Spam-Classifier/README.md) | Hand-coded class priors and word-count scoring |
| 23 | [Comparing Loss Functions](Day-23-Loss-Function/README.md) | MSE and binary cross-entropy |
| 24 | [Character Entropy and KL Divergence](Day-24-Entropy/README.md) | Character distributions, entropy, and smoothed KL divergence |
| 25 | [Polynomial Regression and Bias–Variance](Day-25-Ml-Fundamentals/README.md) | Polynomial models evaluated with held-out MSE |

## Weekly Summaries

- **Week 1 — Days 1–6:** Python fundamentals develop from interactive scripts to a modular, JSON-backed study tracker; Day 7 is the rest and review entry.
- **Week 2 — Days 8–13:** File streaming, decorators, NumPy, Pandas, profiling, and visualization; Day 14 reviews the six project days.
- **Week 3 — Days 15–20:** Text similarity, matrix-based regression, SVD/PCA, gradients, optimizers, and the Eigenfaces experiment; Day 21 is the rest and review entry.
- **Days 22–25:** A partial final sequence covering a toy Naive Bayes example, losses, entropy/KL divergence, and polynomial regression. No later rest-day folder is present, so this repository does not document a fourth rest day.

## Rest-Day Summaries

Rest days are intentional review entries, not missing project implementations:

- [Day 7 — Week 1 review](Day-07-rest-day/README.md): summarizes Days 1–6.
- [Day 14 — Week 2 review](Day-14-Rest-Day/README.md): summarizes Days 8–13.
- [Day 21 — Week 3 review](Day-21-Rest/README.md): summarizes Days 15–20.

## Major Projects

| Project | What the code implements |
|---|---|
| [Study Tracker](Day-06-weekly-project/README.md) | Interactive session entry and viewing, JSON storage, and study-time summaries |
| [Log Streaming](Day-08-Large-File-Streaming-Engine/README.md) | Generator-based log reading, severity counts, and a JSON report |
| [Student Data Cleaner](Day-11-Pandas-Student-Dataset-Cleaner/README.md) | Pandas cleaning, missing-value handling, and per-class mark aggregates |
| [Weekly Data Analysis](Day-13-Weekly-Project/README.md) | Sales-data exploration, a NumPy timing exercise, and two chart scripts |
| [Text Similarity Search](Day-15-Cosine-Similarity-Search-Engine/README.md) | TF-IDF sentence vectors ranked by cosine similarity |
| [Eigenfaces](Day-20-Weekly-project/README.md) | PCA plus KNN experiments using scikit-learn's Olivetti Faces data |
| [Bias–Variance Experiment](Day-25-Ml-Fundamentals/README.md) | Degree-1, degree-3, and degree-15 polynomial regression on synthetic data |

## Mathematics Covered

- **Linear algebra:** matrix multiplication, design matrices, normal equations, SVD, and PCA.
- **Calculus:** partial derivatives, gradient vectors, and central finite differences.
- **Optimization:** gradient descent, a stochastic-gradient variant, momentum, Adam, learning rates, and the Rosenbrock objective.
- **Probability and information theory:** class priors, word-count scoring, empirical distributions, Shannon entropy, and KL divergence.
- **Model evaluation:** mean squared error, classification accuracy, and train/test splits.
- **Model complexity:** polynomial features and an empirical bias–variance discussion.

## Python and Scientific Computing

The implementations use functions, classes, special methods, decorators, generators, modules/packages, exceptions, JSON and text files, list/dictionary aggregation, unit tests, NumPy arrays, Pandas DataFrames, Matplotlib figures, and basic profiling/timing tools.

## Machine-Learning Foundations

The repository includes examples of regression, text feature extraction and similarity, a small hand-coded Naive Bayes-style score, PCA-based KNN classification, dimensionality reduction, loss calculation, and evaluation on held-out data. These are focused learning exercises rather than production-ready models.

## Verified Engineering Work

- A calculator split into operation modules with pytest coverage for arithmetic and division by zero.
- A study tracker separated into CLI, operation, storage, and statistics modules, with tests using temporary files.
- A log processor that yields file lines and summarizes supported severity levels.
- Data workflows that clean and group CSV records, produce JSON summaries, or save charts.
- ML examples that use explicit scikit-learn pipelines, train/test splits, and saved results.

The repository also contains limitations documented in the relevant day entries. For example, the Day 15 search currently computes a top-five ranking but displays only one result; Day 13 requires a `charts/` directory to exist before its plotting script runs. No performance claim is made from the one-pass timing exercises.

## Repository Structure

```text
Ai-Ml-Month-01-Python-and-Maths/
├── Day-01-.../ through Day-25-.../
│   ├── README.md                 # One project or rest-day entry per day
│   ├── *.py                      # Scripts and small modules
│   ├── data/                     # Inputs where present
│   └── results/ or result/       # Checked-in outputs where present
└── README.md                     # This portfolio overview
```

The actual folder names, files, and per-day structures are listed in the individual README files. There is no root-level package, unified dependency file, or notebook collection.

## Installation and Usage

There is no single environment for the full repository. Each project should be run from its own directory, using its own dependency manifest when one is present. The day-level READMEs give the exact command and note when a project uses only the standard library.

For example, to run Day 25 from the repository root:

```bash
cd Day-25-Ml-Fundamentals
python -m venv .venv
```

Activate the environment for your shell, then install and run:

```bash
python -m pip install -r Requirement.txt
python main.py
```

Several project manifests use different filenames (`requirements.txt`, `requirements-dev.txt`, `req.txt`, `requirement.txt`, or `Requirement.txt`); use the exact name documented for that day.

## Learning Outcomes

The checked-in code demonstrates a progression from Python control flow and data structures to modular programs, simple testing, numerical data operations, mathematical implementations, and introductory ML evaluation. The portfolio also records the actual generated artifacts where they are checked in, rather than treating every script output as a measured result.

## Future Roadmap

Natural next steps based on the code are to strengthen automated tests, improve input and storage error handling, make benchmarks compare equivalent work across repeated runs, evaluate ML experiments across multiple splits, and document uncertainty alongside metrics. These are proposed improvements, not completed features.

## Post-Month Review

- [Day 26 — Repository Review and Documentation Cleanup](Day-26-Repository-Review-and-Cleanup/README.md): documents the review of all 25 day folders, the documentation standardization, and code-quality follow-ups. Source code was not refactored as part of this milestone.
- [Day 27 — Month 01 Final Review](Day-27-Month-01-Final-Review/README.md): summarizes the month's verified projects and outlines a proposed Month 02 direction toward machine learning and deep learning.
