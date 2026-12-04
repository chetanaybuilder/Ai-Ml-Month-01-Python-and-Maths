<p align="center">
  <img src="assets/hero-banner.gif" alt="Looping AI and machine-learning banner with a rotating faceted 3D core, colorful orbital rings, luminous nodes, and the Month 01 Python and mathematics title">
</p>

<p align="center">
  <sub>Procedurally rendered 3D loop · <a href="assets/hero-banner.png">Static poster fallback</a></sub>
</p>

<h1 align="center">AI / ML ENGINEERING</h1>

<p align="center">
  <strong>MONTH 01</strong><br>
  <strong>PYTHON &amp; MATHEMATICS</strong><br>
  <em>From Python fundamentals to the mathematical foundations of machine learning.</em>
</p>

<p align="center">
  A code-backed learning record: 25 project and recovery days, followed by two documentation milestones.
</p>

---

## 00 / The Research Path

The first month moves from programming fundamentals through scientific computing and mathematical ideas to small, verifiable machine-learning experiments. The banner is an original rendered GIF: a rotating faceted polyhedron, three colored orbital rings, and luminous data nodes animate as a pre-rendered image. The diagrams below remain static Mermaid visuals; no JavaScript, custom CSS, or live WebGL is required.

```mermaid
flowchart LR
    P["01 · PYTHON FOUNDATIONS<br/>input · functions · modules · tests"]
    S["02 · SCIENTIFIC COMPUTING<br/>NumPy · Pandas · Matplotlib"]
    M["03 · MATHEMATICAL FOUNDATIONS<br/>matrices · PCA · gradients · entropy"]
    L["04 · ML FOUNDATIONS<br/>features · regression · classification"]
    E["05 · ENGINEERING PROJECTS<br/>data · experiments · evaluation"]

    P --> S --> M --> L --> E

    classDef python fill:#0b1d32,stroke:#35e4ff,color:#f7fbff,stroke-width:3px;
    classDef science fill:#10271f,stroke:#54f0b0,color:#f7fbff,stroke-width:3px;
    classDef math fill:#211332,stroke:#c084fc,color:#f7fbff,stroke-width:3px;
    classDef ml fill:#32152a,stroke:#ff6ba6,color:#f7fbff,stroke-width:3px;
    classDef engineering fill:#332012,stroke:#ffb454,color:#f7fbff,stroke-width:3px;
    class P python;
    class S science;
    class M math;
    class L ml;
    class E engineering;
```

### About video playback

GitHub README rendering does not provide a reliable portable player for externally hosted video. GitHub supports video uploads in issue, pull-request, and discussion contexts, but that is different from embedding a playable video in a repository README. This page uses a checked-in animated GIF, its static PNG fallback, Mermaid diagrams, and verified project images; it does not pretend the GIF is a video player or link unrelated stock footage. See [GitHub's file-attachment guidance](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files).

## 01 / The Month at a Glance

This repository contains 25 original day entries: 22 project days and three planned rest/review days. Days 26 and 27 are additional documentation milestones, not extra project implementations.

| Stage | What the repository actually covers |
|---|---|
| **01 · Python foundations** | CLI input, control flow, strings, dictionaries, files, JSON, classes, packages, tests, decorators, and generators. [Days 1–9](#stage-01-python-foundations) |
| **02 · Scientific computing** | NumPy array operations, Pandas data cleaning, Matplotlib, profiling, and small timing exercises. [Days 10–13](#stage-02-scientific-computing) |
| **03 · Mathematical foundations** | Matrix products, normal-equation regression, SVD/PCA, gradients, optimizers, losses, entropy, and KL divergence. [Days 16–19 and 23–24](#stage-03-mathematical-foundations) |
| **04 · ML foundations** | TF-IDF similarity, a toy Naive Bayes-style example, PCA plus KNN, and polynomial regression evaluation. [Days 15, 17, 20, and 22–25](#stage-04-machine-learning-foundations) |
| **05 · Engineering projects** | Modular applications, JSON persistence, streaming, data workflows, an Eigenfaces experiment, and saved visual outputs. [Project showcase](#stage-05-engineering-projects) |

## Stage 01: Python Foundations

The first projects build from interactive scripts to small modular applications. They cover input validation, text processing, file I/O, objects, packages, tests, decorators, and generator-based processing.

| Day | Entry | Focus |
|---:|---|---|
| 01 | [Number Guessing Game](Day-01-Number-guessing-game/README.md) | Input, validation, random values, and loops |
| 02 | [Word Frequency Analyzer](Day-02-Word-Frequency-Analyzer/README.md) | Text normalization and dictionary counting |
| 03 | [Log File Parser and JSON Reporter](Day-03-Log-file-parser-and-json-reporter/README.md) | File processing and structured JSON output |
| 04 | [Bank Account Management with OOP](Day-04-Bank-Account-Management-OOP/README.md) | Classes, state, validation, and special methods |
| 05 | [Calculator Package and Tests](Day-05-Python-Modules-Packages-Testing/README.md) | Package structure, function dispatch, and pytest |
| 06 | [Study Tracker](Day-06-weekly-project/README.md) | Modular CLI, JSON persistence, statistics, and tests |
| 07 | [Rest & weekly review](Day-07-rest-day/README.md) | Deliberate recovery after Days 1–6 |
| 08 | [Log File Streaming and Summary](Day-08-Large-File-Streaming-Engine/README.md) | Generators, record filtering, and aggregation |
| 09 | [Smart Function Manager](Day-09-Smart-Function-Manager/README.md) | Decorators, closures, and call monitoring |

## Stage 02: Scientific Computing

These projects apply numerical arrays and tabular workflows, then visualize and inspect selected operations. Timing examples are learning exercises, not general performance benchmarks.

| Day | Entry | Focus |
|---:|---|---|
| 10 | [Python Loops and NumPy Vectorization](Day-10-Numpy-Vectorization-Benchmark/README.md) | Array operations and a timing comparison |
| 11 | [Student Dataset Cleaner](Day-11-Pandas-Student-Dataset-Cleaner/README.md) | CSV cleaning and grouped summaries |
| 12 | [Matplotlib and Basic Profiling](Day-12-Matplotlib-Profiling/README.md) | A bar chart, `cProfile`, and `timeit` |
| 13 | [Data Analysis and Vectorization Project](Day-13-Weekly-Project/README.md) | Sales-data exploration, timing, and charts |
| 14 | [Rest & weekly review](Day-14-Rest-Day/README.md) | Deliberate recovery after Days 8–13 |

## Stage 03: Mathematical Foundations

The mathematical work makes selected ideas executable: matrix algebra for regression, decompositions for dimensionality reduction, finite differences for gradient checking, iterative optimization, and information-theoretic quantities.

| Day | Entry | Focus |
|---:|---|---|
| 16 | [Matrix Multiplication and Linear Regression](Day-16-Matrix-and-Linear-Regression/README.md) | Matrix products, design matrices, and the normal equation |
| 17 | [SVD and PCA](Day-17-Sdv-Pca/README.md) | Low-rank image reconstruction and feature reduction |
| 18 | [Analytical and Numerical Gradients](Day-18-Calculus/README.md) | Partial derivatives and central differences |
| 19 | [Comparing Optimization Algorithms](Day-19-Optimizers/README.md) | Gradient descent variants on the Rosenbrock function |
| 23 | [Comparing Loss Functions](Day-23-Loss-Function/README.md) | Mean squared error and binary cross-entropy |
| 24 | [Character Entropy and KL Divergence](Day-24-Entropy/README.md) | Character distributions, entropy, and smoothed KL divergence |

## Stage 04: Machine-Learning Foundations

The repository includes both library-based workflows and small hand-coded demonstrations. These are foundational exercises rather than production models.

| Day | Entry | Focus |
|---:|---|---|
| 15 | [TF-IDF and Cosine-Similarity Search](Day-15-Cosine-Similarity-Search-Engine/README.md) | Vector-space text retrieval |
| 17 | [SVD and PCA](Day-17-Sdv-Pca/README.md) | Dimensionality reduction and reconstruction |
| 20 | [Eigenfaces: PCA and KNN](Day-20-Weekly-project/README.md) | Face-classification experiment with a stratified holdout |
| 22 | [Naive Bayes Spam Classification Example](Day-22-Naive-Bay-Spam-Classifier/README.md) | Toy word-count scoring from a fixed sample |
| 25 | [Polynomial Regression and Bias–Variance](Day-25-Ml-Fundamentals/README.md) | Polynomial models evaluated using held-out MSE |

## 06 / Monthly Progress Map

Each day links to its own README. Rest days are shown as planned recovery and consolidation milestones, not missing projects.

| Day | Milestone | Verified focus |
|---:|---|---|
| 01 | [Number Guessing Game](Day-01-Number-guessing-game/README.md) | CLI input, validation, random numbers |
| 02 | [Word Frequency Analyzer](Day-02-Word-Frequency-Analyzer/README.md) | String processing and counts |
| 03 | [Log Parser and JSON Reporter](Day-03-Log-file-parser-and-json-reporter/README.md) | File parsing and JSON |
| 04 | [Bank Account OOP](Day-04-Bank-Account-Management-OOP/README.md) | Classes and validated state |
| 05 | [Calculator Package and Tests](Day-05-Python-Modules-Packages-Testing/README.md) | Modules, packages, and pytest |
| 06 | [Study Tracker](Day-06-weekly-project/README.md) | JSON-backed modular CLI |
| 07 | [Rest & Review](Day-07-rest-day/README.md) | Week 1 recovery |
| 08 | [Log Streaming](Day-08-Large-File-Streaming-Engine/README.md) | Generators and severity counts |
| 09 | [Smart Function Manager](Day-09-Smart-Function-Manager/README.md) | Decorators and closures |
| 10 | [NumPy Vectorization](Day-10-Numpy-Vectorization-Benchmark/README.md) | Array arithmetic and timing |
| 11 | [Pandas Data Cleaner](Day-11-Pandas-Student-Dataset-Cleaner/README.md) | CSV cleaning and aggregation |
| 12 | [Matplotlib and Profiling](Day-12-Matplotlib-Profiling/README.md) | Plotting and basic profiling |
| 13 | [Weekly Data Analysis](Day-13-Weekly-Project/README.md) | Sales analysis and visualizations |
| 14 | [Rest & Review](Day-14-Rest-Day/README.md) | Week 2 recovery |
| 15 | [Similarity Search](Day-15-Cosine-Similarity-Search-Engine/README.md) | TF-IDF and cosine similarity |
| 16 | [Matrices and Regression](Day-16-Matrix-and-Linear-Regression/README.md) | Matrix multiplication and normal equation |
| 17 | [SVD and PCA](Day-17-Sdv-Pca/README.md) | Reconstruction and dimensionality reduction |
| 18 | [Gradient Check](Day-18-Calculus/README.md) | Analytical versus numerical gradients |
| 19 | [Optimizers](Day-19-Optimizers/README.md) | Iterative optimization |
| 20 | [Eigenfaces Weekly Project](Day-20-Weekly-project/README.md) | PCA plus KNN |
| 21 | [Rest & Review](Day-21-Rest/README.md) | Week 3 recovery |
| 22 | [Naive Bayes Example](Day-22-Naive-Bay-Spam-Classifier/README.md) | Class priors and word-count scores |
| 23 | [Loss Functions](Day-23-Loss-Function/README.md) | MSE and binary cross-entropy |
| 24 | [Entropy](Day-24-Entropy/README.md) | Entropy and KL divergence |
| 25 | [ML Fundamentals](Day-25-Ml-Fundamentals/README.md) | Polynomial regression and test MSE |
| 26 | [Repository Review](Day-26-Repository-Review-and-Cleanup/README.md) | Documentation and structure review |
| 27 | [Month 01 Final Review](Day-27-Month-01-Final-Review/README.md) | Consolidation and proposed next direction |

## Stage 05: Engineering Projects

| Project | Implementation | Technologies |
|---|---|---|
| [Study Tracker](Day-06-weekly-project/README.md) | Adds and retrieves study sessions in JSON and summarizes study time | Python standard library |
| [Log Streaming](Day-08-Large-File-Streaming-Engine/README.md) | Reads records lazily, counts supported severities, saves JSON | Python standard library |
| [Student Data Cleaner](Day-11-Pandas-Student-Dataset-Cleaner/README.md) | Cleans a CSV and groups mark statistics by class | Pandas |
| [Weekly Data Analysis](Day-13-Weekly-Project/README.md) | Explores sales data and generates product/timing charts | Pandas, NumPy, Matplotlib |
| [Similarity Search](Day-15-Cosine-Similarity-Search-Engine/README.md) | Represents sentences with TF-IDF and ranks by cosine similarity | NumPy, scikit-learn |
| [Eigenfaces](Day-20-Weekly-project/README.md) | Tests PCA feature counts with a KNN classifier | NumPy, Matplotlib, scikit-learn |
| [Bias–Variance Experiment](Day-25-Ml-Fundamentals/README.md) | Compares degree 1, 3, and 15 polynomial pipelines | NumPy, Matplotlib, scikit-learn |

### Visual evidence from checked-in outputs

**SVD and PCA reconstruction — Day 17**

![Original digit, low-rank SVD reconstruction, and PCA reconstruction](Day-17-Sdv-Pca/svd_pca_comparison.png)

**Eigenfaces samples — Day 20**

![Sample faces from the checked-in Olivetti Faces output](Day-20-Weekly-project/results/sample_faces.png)

**Polynomial regression — Day 25**

![Polynomial regression curves from the checked-in experiment](Day-25-Ml-Fundamentals/result/bias_variance_tradeoff.png)

The Day 20 accuracy chart is also available as [accuracy_vs_components.png](Day-20-Weekly-project/results/accuracy_vs_components.png). No extra metrics are inferred from these images.

## 08 / Mathematical and AI Visual Notes

The flow below summarizes real code paths; it is a conceptual map, not a neural-network implementation.

```mermaid
flowchart LR
    T["Sentences"] --> TF["TF-IDF vectors"]
    TF --> CS["Cosine similarity"]
    CS --> R["Ranked search result"]

    I["Digit / face data"] --> PCA["PCA projection"]
    PCA --> KNN["KNN classification"]
    KNN --> A["Held-out accuracy"]

    X["Input values"] --> PF["Polynomial features"]
    PF --> LR["Linear regression"]
    LR --> MSE["Test-set MSE"]

    classDef data fill:#101d35,stroke:#47d7ff,color:#f4f8ff;
    classDef transform fill:#211a42,stroke:#a78bfa,color:#f4f8ff;
    classDef model fill:#171b3d,stroke:#58c7ff,color:#f4f8ff;
    classDef result fill:#111e2c,stroke:#5eead4,color:#f4f8ff;
    class T,I,X data;
    class TF,PCA,PF transform;
    class CS,KNN,LR model;
    class R,A,MSE result;
```

Month 01 code covers matrix multiplication, the normal equation, SVD, PCA, gradient verification, optimizers, loss functions, entropy, and KL divergence. Neural networks and deep learning are not implemented in this month's project folders; they are part of the future learning direction below.

### Month 02 preview — neural-network concept

This is a conceptual schematic for a future topic, not a model built in Month 01:

```mermaid
flowchart LR
    I1["Input x₁"] --> H1["Hidden unit"]
    I1 --> H2["Hidden unit"]
    I2["Input x₂"] --> H1
    I2 --> H2
    H1 --> O["Output ŷ"]
    H2 --> O

    classDef input fill:#101d35,stroke:#47d7ff,color:#f4f8ff;
    classDef hidden fill:#211a42,stroke:#a78bfa,color:#f4f8ff;
    classDef output fill:#111e2c,stroke:#5eead4,color:#f4f8ff;
    class I1,I2 input;
    class H1,H2 hidden;
    class O output;
```

## 09 / Month 01 — The Foundation

### What I learned

- **Programming:** input handling, control flow, strings, functions, classes, exceptions, modules, packages, decorators, generators, and tests.
- **Scientific computing:** NumPy arrays and vectorization, Pandas transformations, Matplotlib figures, and basic profiling/timing.
- **Mathematics:** matrix operations, least-squares regression, SVD/PCA, derivatives, gradients, optimization, probability, entropy, and divergence.
- **ML foundations:** TF-IDF features, similarity search, toy Naive Bayes-style scoring, PCA plus KNN, polynomial regression, and held-out evaluation.

### What I built

Across the 25 original days, the repository contains 22 project entries and three rest/review milestones. Larger project examples include the JSON-backed Study Tracker, streaming log summary, tabular data workflows, Eigenfaces PCA+KNN experiment, and bias–variance regression demonstration. Day 26 records the repository/documentation review; Day 27 consolidates the month.

### Engineering skills developed

- Organizing code into modules with distinct responsibilities.
- Using JSON and CSV files for small data workflows.
- Exercising functionality with pytest and `unittest` where tests exist.
- Documenting run commands, outputs, dependencies, and limitations against source.

### Challenges and areas to revisit

- The Day 15 search calculates a top-five ranking but currently prints only one result.
- Day 13's plotting script expects a `charts/` directory to exist.
- Day 10 compares non-equivalent filtering outputs in its timing exercise.
- Day 6's storage helper can return an empty list after certain read/JSON errors.
- Day 19's stochastic update is not seeded; repeatability should be considered when interpreting its plot.

These are source observations, not changes made by this README update. No Python implementation was modified.

### Key lesson

Mathematics becomes more concrete when it is implemented and evaluated, while trustworthy engineering communication requires separating what the code does from what it could do next.

## 10 / Technology Stack

<p align="center">
  <img src="assets/technology-stack.svg" alt="Color-coded technology stack: Python, NumPy, Pandas, Matplotlib, scikit-learn, pytest, and unittest grouped by their role in the projects">
</p>

- **Python** and standard library modules for application structure, data access, tests, profiling, and timing.
- **NumPy** for arrays and numerical operations.
- **Pandas** for tabular data handling.
- **Matplotlib** for visual outputs.
- **scikit-learn** for TF-IDF, regression, PCA, train/test splitting, and KNN.
- **pytest** and **unittest** for the projects that include tests.

Dependencies are project-specific; there is no shared root requirements file.

## 11 / Installation and Use

Run each project from its own directory and follow that day's README. For example, on Day 25:

```bash
cd Day-25-Ml-Fundamentals
python -m venv .venv
```

Activate the virtual environment for your shell, then install and run:

```bash
python -m pip install -r Requirement.txt
python main.py
```

Other projects may use a differently named dependency file or only the Python standard library. Check the linked project README before installing.

## 12 / Repository Structure

```text
Ai-Ml-Month-01-Python-and-Maths/
├── Day-01-.../ through Day-25-.../   # Learning projects and three rest days
├── Day-26-Repository-Review-and-Cleanup/
├── Day-27-Month-01-Final-Review/
├── assets/                           # Root README banner, poster, and stack graphic
└── README.md                         # This portfolio overview
```

The daily folders contain their own source, inputs, manifests, tests, or result images where applicable. The repository has no root application package or Jupyter notebook collection.

## 13 / Month 02 — Next Direction

The next stage is to move toward deeper **machine learning and deep learning** study: strengthen data preparation and evaluation, work through supervised and unsupervised methods more systematically, then progress to neural-network fundamentals and small deep-learning experiments. This is a proposed roadmap, not work completed in Month 01.

---

<p align="center">
  <sub>MONTH 01 · PYTHON / MATHEMATICS / SCIENTIFIC COMPUTING / ML FOUNDATIONS</sub><br>
  <sub>Understand the idea. Implement the workflow. Verify the result.</sub>
</p>
