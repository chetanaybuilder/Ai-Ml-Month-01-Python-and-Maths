# Day 20 — Eigenfaces: PCA and KNN

A face-classification experiment that evaluates a PCA-plus-K-nearest-neighbors pipeline at several component counts.

## Overview

The weekly project uses scikit-learn's Olivetti Faces dataset to explore dimensionality reduction before classification. It records test accuracy for multiple PCA sizes and saves visual summaries.

## What I Learned

- Load a built-in scikit-learn image dataset.
- Split data into stratified training and test sets.
- Compose preprocessing, PCA, and a KNN classifier in a pipeline.
- Compare measured accuracy across feature dimensions.

## What I Built

`main.py` loads Olivetti Faces, saves a sample of ten images, then uses a 75/25 stratified split. For each of 10, 20, 30, 50, and 100 PCA components, it fits `StandardScaler`, PCA, and a 3-neighbor classifier, prints test accuracy, and saves an accuracy plot. The script reports the best result from this one split.

The dataset is obtained through `fetch_olivetti_faces`; the first run may require network access, while later runs may use scikit-learn's local cache.

## Technical Architecture

```mermaid
flowchart LR
    DATA["Fetch Olivetti Faces"] --> SAMPLES["Save sample-face image"]
    DATA --> SPLIT["Stratified 75/25 split"]
    SPLIT --> LOOP["Evaluate component counts<br/>10, 20, 30, 50, 100"]
    LOOP --> SCALE["StandardScaler"]
    SCALE --> PCA["PCA"]
    PCA --> KNN["3-neighbor KNN"]
    KNN --> ACC["Held-out accuracy"]
    ACC --> PLOT["Accuracy-by-components plot"]
```

## Technical Concepts

- PCA and dimensionality reduction
- Standardization and scikit-learn pipelines
- K-nearest-neighbors classification
- Stratified train/test split and accuracy

## Technologies Used

- Python
- NumPy
- Matplotlib
- scikit-learn

## Project Structure

```text
Day-20-Weekly-project/
├── main.py
├── requirements.txt
├── results/
│   ├── accuracy_vs_components.png
│   └── sample_faces.png
└── README.md
```

## How to Run

From this directory:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Results and Output

The checked-in `results/` folder contains sample-face and accuracy-curve images. Running the program refreshes these artifacts and prints the data dimensions, per-component test accuracy, and the best result observed in that run. No metric is asserted here because it is an experiment result rather than a code-independent constant.

## Key Takeaways

PCA component count affects the representation supplied to the classifier, and accuracy should be measured on held-out data. The result here comes from one fixed split and one model configuration.

## Next Steps

Repeat evaluation across splits, report uncertainty, and compare against a no-PCA baseline using the same evaluation protocol.
