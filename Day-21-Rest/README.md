# Week 3 — Rest & Weekly Review

## Purpose

Day 21 is reserved for rest and consolidation after Days 15–20. No new project or implementation is attributed to this day.

## What I Learned This Week

- **Day 15:** Represent sentences with TF-IDF and rank them using cosine similarity.
- **Day 16:** Multiply matrices and express a small linear-regression fit with the normal equation.
- **Day 17:** Use SVD for low-rank image reconstruction and PCA for feature reduction.
- **Day 18:** Compare analytical gradients with central finite-difference estimates.
- **Day 19:** Implement gradient descent, a stochastic variant, momentum, and Adam on the Rosenbrock function.
- **Day 20:** Evaluate a PCA-plus-KNN pipeline on Olivetti Faces using a stratified holdout split.

## What I Built This Week

- [Day 15 — TF-IDF and Cosine-Similarity Search](../Day-15-Cosine-Similarity-Search-Engine/README.md)
- [Day 16 — Matrix Multiplication and Linear Regression](../Day-16-Matrix-and-Linear-Regression/README.md)
- [Day 17 — SVD and PCA](../Day-17-Sdv-Pca/README.md)
- [Day 18 — Analytical and Numerical Gradients](../Day-18-Calculus/README.md)
- [Day 19 — Comparing Optimization Algorithms](../Day-19-Optimizers/README.md)
- [Day 20 — Eigenfaces: PCA and KNN](../Day-20-Weekly-project/README.md)

## Weekly Technical Progress

The work links mathematical ideas to small implementations: vector representations for text, matrix algebra for regression, low-dimensional representations, gradient calculations, iterative optimization, and a supervised classification pipeline.

## Technical Difficulties and Limitations

The repository does not record personal difficulties from the week. Source review identifies several limitations: Day 15 expects its sentence file under `data/` although the checked-in file is at the project root, and its output loop displays only one ranked result; Day 16 evaluates on its fitting examples; Day 19 is unseeded; Day 20 reports one holdout split.

## Knowledge Consolidated

The projects connect vector-space text search and matrix-based regression with SVD/PCA, gradient calculations, iterative optimization, and a PCA-plus-KNN classification workflow. They also show that data paths, evaluation design, and repeatability are part of an experiment's engineering.

## Concepts to Revisit and Practice

- Align Day 15's expected input path with the tracked file, test empty queries, and verify that every ranked result is printed.
- Separate Day 16 fitting and evaluation data before interpreting prediction error.
- Seed or repeat Day 19's stochastic experiments to assess variability.
- Compare Day 20 across repeated stratified splits and against a consistent baseline.

## Next Week's Direction

The repository continues with a small hand-coded Naive Bayes example, loss-function calculations, entropy and KL divergence, and a polynomial-regression bias/variance demonstration on Days 22–25. No Day 22–25 rest-day folder exists in this repository.
