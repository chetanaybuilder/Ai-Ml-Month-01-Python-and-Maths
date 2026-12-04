# Day 17 — SVD and PCA

A visual comparison of low-rank reconstruction of a handwritten digit and PCA-based feature reduction on the digits dataset.

## Overview

The script explores two related linear-algebra techniques: singular value decomposition applied directly to one 8×8 image, and PCA applied to the full flattened digits dataset.

## What I Learned

- Decompose a matrix with singular value decomposition.
- Reconstruct an image from a selected set of singular components.
- Fit PCA, transform features, and map reduced features back to the original space.
- Read explained-variance ratios as a summary of retained variation.

## What I Built

`main.py` loads scikit-learn's digits data. It reconstructs the first image using the top three singular components, then reduces the dataset from 64 features to 10 PCA components and reconstructs the first sample. The script saves a three-panel comparison figure and prints feature counts and PCA variance retained.

## Technical Architecture

```mermaid
flowchart LR
    DATA["Digits dataset"] --> IMAGE["First 8x8 image"]
    IMAGE --> SVD["SVD: retain 3 components"]
    SVD --> RECON["Low-rank reconstruction"]

    DATA --> FLAT["Flatten images: 64 features"]
    FLAT --> PCA["PCA: reduce to 10 components"]
    PCA --> INVERSE["Inverse-transform first sample"]

    RECON --> FIG["Comparison figure"]
    INVERSE --> FIG
```

## Technical Concepts

- Matrix factorization: SVD
- Low-rank approximation and image reconstruction
- Principal component analysis
- Explained variance and inverse transformation

## Technologies Used

- Python
- NumPy
- Matplotlib
- scikit-learn

## Project Structure

```text
Day-17-Sdv-Pca/
├── main.py
├── requirements.txt
├── svd_pca_comparison.png
└── README.md
```

## How to Run

From this directory:

```bash
python -m pip install -r requirements.txt
python main.py
```

The script saves the figure in the current working directory and does not require downloading the digits dataset.

## Results and Output

The checked-in `svd_pca_comparison.png` shows the original image, the rank-three SVD reconstruction, and the PCA reconstruction. At runtime, `main.py` overwrites this figure and prints the number of input/output features and variance retained.

## Key Takeaways

SVD and PCA both support lower-dimensional representations, but the script applies them in different ways: SVD directly to one image matrix, PCA to flattened dataset samples.

## Next Steps

Compare reconstruction error across component counts and record a quantitative measure alongside the visualization.
