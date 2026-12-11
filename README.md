<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:07111f,50:142744,100:1b0d32&height=220&section=header&text=PYTHON%20%2B%20MATHEMATICS&fontSize=42&fontColor=EAFBFF&animation=fadeIn&fontAlignY=38&desc=MONTH%2001%20%E2%80%A2%20AI%2FML%20FOUNDATIONS&descAlignY=60&descSize=18" alt="Capsule Render header for Python and mathematics foundations">
</p>

<p align="center">
  <img src="assets/hero-banner.gif" alt="Animated geometric computational core for Month 01" width="860">
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=18&duration=2800&pause=700&color=00E7FF&center=true&vCenter=true&width=850&lines=Python+internals+%E2%86%92+numerical+computing;Linear+algebra+%E2%86%92+optimization+%E2%86%92+ML;Build+from+first+principles%2C+inspect+every+trade-off" alt="Typing animation summarizing the learning path">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/NumPy-numerical%20computing-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy">
  <img src="https://img.shields.io/badge/Pandas-data%20workflows-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/scikit--learn-ML%20experiments-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn">
  <img src="https://img.shields.io/badge/day%20folders-27-7C3AED?style=for-the-badge" alt="27 day folders">
</p>

<h1 align="center">AI / ML ENGINEERING · MONTH 01</h1>

<p align="center">
  <strong>Python, mathematics, scientific computing, and machine-learning foundations</strong><br>
  Build the mechanics. Inspect the math. Measure the result.
</p>

<table align="center">
  <tr>
    <td align="center"><strong>27</strong><br>day folders</td>
    <td align="center"><strong>22</strong><br>project days</td>
    <td align="center"><strong>43</strong><br>Python files</td>
    <td align="center"><strong>8</strong><br>checked-in test cases</td>
    <td align="center"><strong>113</strong><br>tracked files</td>
  </tr>
</table>

<p align="center">
  <sub>Three recovery/review days · Two documentation milestones · No root-level dependency environment</sub>
</p>

---

## What this repository is

Month 01 is a source-backed learning sequence from Python fundamentals to small numerical and machine-learning experiments. It favors executable building blocks over black-box abstraction: count tokens with dictionaries, read records with generators, construct matrices and gradients, compare optimization updates, and inspect held-out model behavior.

The repository is a collection of **independent daily projects**, not one installable application. Days 1–25 contain 22 project entries and three recovery/review entries (Days 7, 14, and 21); Days 26–27 document and review the month. Dependencies and working directories are project-specific.

<blockquote>
  <strong>Engineering approach:</strong> derive a small idea, implement it visibly, test what can be tested, and document its limits.
</blockquote>

## Architecture

The layers below describe connections represented by the checked-in projects. This is a conceptual map, not a single runtime pipeline.

<p align="center">
  <img src="assets/architecture-stack.svg" alt="Isometric architecture diagram connecting Python application patterns, numerical mathematics, data and machine-learning workflows, and project outputs" width="900">
</p>

<p align="center">
  <img src="assets/technology-stack.svg" alt="Python, NumPy, Pandas, Matplotlib, scikit-learn, pytest, and unittest technology stack" width="900">
</p>

| Layer | What is actually present | Example days |
|---|---|---|
| Python internals and CLI | Input loops, functions, dictionaries, classes, modules, decorators, generators, JSON and file workflows | 1–9 |
| Numerical foundation | NumPy arrays, vectorization timing, matrix products, least-squares equations, gradients, losses and information measures | 10, 16–19, 23–24 |
| Data and visualization | CSV cleanup, grouped analysis, charts, profiling and runtime timing | 11–13 |
| ML workflows | TF-IDF ranking, toy word-count classification, PCA, KNN and polynomial regression | 15, 17, 20, 22, 25 |
| Evidence and quality | CLI output, JSON reports, figures, checked-in results, pytest and unittest examples | 3, 5–6, 8, 10–13, 17, 20, 25 |

## Repository map: all 27 days

The links below point to the existing day-level documentation. Source filenames and the checked-in inputs/outputs are named explicitly; **rest/review days and the final documentation days do not contain application code**.

| Day | Folder / actual implementation and data files | Domain |
|---:|---|---|
| [01](Day-01-Number-guessing-game/README.md) | [`Number.py`](Day-01-Number-guessing-game/Number.py) | Number-guessing CLI; random number, bounded guesses |
| [02](Day-02-Word-Frequency-Analyzer/README.md) | [`text_analyzer.py`](Day-02-Word-Frequency-Analyzer/text_analyzer.py) | Text normalization and word-frequency counting |
| [03](Day-03-Log-file-parser-and-json-reporter/README.md) | [`main.py`](Day-03-Log-file-parser-and-json-reporter/main.py), [`app.log`](Day-03-Log-file-parser-and-json-reporter/app.log), [`summary.json`](Day-03-Log-file-parser-and-json-reporter/summary.json) | Log classification and JSON reporting |
| [04](Day-04-Bank-Account-Management-OOP/README.md) | [`main.py`](Day-04-Bank-Account-Management-OOP/main.py) | `BankAccount` class, validation, dunder methods |
| [05](Day-05-Python-Modules-Packages-Testing/README.md) | [`main.py`](Day-05-Python-Modules-Packages-Testing/main.py), [`calculator/`](Day-05-Python-Modules-Packages-Testing/calculator/), [`tests/test_calculator.py`](Day-05-Python-Modules-Packages-Testing/tests/test_calculator.py), [`requirements-dev.txt`](Day-05-Python-Modules-Packages-Testing/requirements-dev.txt) | Arithmetic package, interactive CLI, pytest |
| [06](Day-06-weekly-project/README.md) | [`main.py`](Day-06-weekly-project/main.py), [`trackers/`](Day-06-weekly-project/trackers/), [`tests/test_operation.py`](Day-06-weekly-project/tests/test_operation.py), [`data/session.json`](Day-06-weekly-project/data/session.json) | JSON-backed study tracker and statistics |
| [07](Day-07-rest-day/README.md) | Recovery/review entry | Week-one consolidation; no code |
| [08](Day-08-Large-File-Streaming-Engine/README.md) | [`main.py`](Day-08-Large-File-Streaming-Engine/main.py), [`src/`](Day-08-Large-File-Streaming-Engine/src/), [`data/sample.log`](Day-08-Large-File-Streaming-Engine/data/sample.log), [`report.json`](Day-08-Large-File-Streaming-Engine/report.json) | Generator-based log summary |
| [09](Day-09-Smart-Function-Manager/README.md) | [`main.py`](Day-09-Smart-Function-Manager/main.py), [`decorators/manager.py`](Day-09-Smart-Function-Manager/decorators/manager.py) | Decorator, closure state and call logging |
| [10](Day-10-Numpy-Vectorization-Benchmark/README.md) | [`main.py`](Day-10-Numpy-Vectorization-Benchmark/main.py) | Million-element Python vs NumPy timing exercise |
| [11](Day-11-Pandas-Student-Dataset-Cleaner/README.md) | [`main.py`](Day-11-Pandas-Student-Dataset-Cleaner/main.py), [`data/messy_student.csv`](Day-11-Pandas-Student-Dataset-Cleaner/data/messy_student.csv) | Pandas cleaning, imputation and grouped summaries |
| [12](Day-12-Matplotlib-Profiling/README.md) | [`main.py`](Day-12-Matplotlib-Profiling/main.py), [`data/data.txt`](Day-12-Matplotlib-Profiling/data/data.txt) | Charting, cProfile, pstats and timeit |
| [13](Day-13-Weekly-Project/README.md) | [`analysis.py`](Day-13-Weekly-Project/analysis.py), [`main.py`](Day-13-Weekly-Project/main.py), [`vectorization.py`](Day-13-Weekly-Project/vectorization.py), [`visualization.py`](Day-13-Weekly-Project/visualization.py), [`data/dataset.csv`](Day-13-Weekly-Project/data/dataset.csv) | Sales analysis, a vectorization comparison and charts |
| [14](Day-14-Rest-Day/README.md) | Recovery/review entry | Week-two consolidation; no code |
| [15](Day-15-Cosine-Similarity-Search-Engine/README.md) | [`main.py`](Day-15-Cosine-Similarity-Search-Engine/main.py), [`sentences.txt`](Day-15-Cosine-Similarity-Search-Engine/sentences.txt) | TF-IDF and cosine-similarity ranking exercise |
| [16](Day-16-Matrix-and-Linear-Regression/README.md) | [`Project-01-Matrix-Multiplication/Matrix.py`](Day-16-Matrix-and-Linear-Regression/Project-01-Matrix-Multiplication/Matrix.py), [`Project-02-Linear-Regression/Linear.py`](Day-16-Matrix-and-Linear-Regression/Project-02-Linear-Regression/Linear.py) | Matrix product and normal-equation regression |
| [17](Day-17-Sdv-Pca/README.md) | [`main.py`](Day-17-Sdv-Pca/main.py), [`svd_pca_comparison.png`](Day-17-Sdv-Pca/svd_pca_comparison.png) | SVD reconstruction and PCA on digits |
| [18](Day-18-Calculus/README.md) | [`main.py`](Day-18-Calculus/main.py) | Analytical gradient and central-difference check |
| [19](Day-19-Optimizers/README.md) | [`main.py`](Day-19-Optimizers/main.py) | Gradient descent, stochastic variant, Momentum and Adam |
| [20](Day-20-Weekly-project/README.md) | [`main.py`](Day-20-Weekly-project/main.py), [`results/`](Day-20-Weekly-project/results/) | PCA + 3-neighbor KNN Eigenfaces experiment |
| [21](Day-21-Rest/README.md) | Recovery/review entry | Week-three consolidation; no code |
| [22](Day-22-Naive-Bay-Spam-Classifier/README.md) | [`main.py`](Day-22-Naive-Bay-Spam-Classifier/main.py) | Fixed-data, hand-coded Naive Bayes-style word scoring |
| [23](Day-23-Loss-Function/README.md) | [`main.py`](Day-23-Loss-Function/main.py) | Mean squared error and binary cross-entropy |
| [24](Day-24-Entropy/README.md) | [`main.py`](Day-24-Entropy/main.py) | Character entropy and smoothed KL divergence |
| [25](Day-25-Ml-Fundamentals/README.md) | [`main.py`](Day-25-Ml-Fundamentals/main.py), [`result/`](Day-25-Ml-Fundamentals/result/) | Polynomial regression and bias/variance learning exercise |
| [26](Day-26-Repository-Review-and-Cleanup/README.md) | Documentation milestone | Repository review; no code |
| [27](Day-27-Month-01-Final-Review/README.md) | Documentation milestone | Month-end retrospective; no code |

### Python module inventory

These are the checked-in Python modules, grouped by the project that owns them. `__init__.py` package files are included; 43 files total.

<details>
<summary><strong>Days 1–9 · Python, packages, tests and streaming</strong></summary>

- Day 01: `Day-01-Number-guessing-game/Number.py`
- Day 02: `Day-02-Word-Frequency-Analyzer/text_analyzer.py`
- Day 03: `Day-03-Log-file-parser-and-json-reporter/main.py`
- Day 04: `Day-04-Bank-Account-Management-OOP/main.py`
- Day 05: `Day-05-Python-Modules-Packages-Testing/main.py`; `calculator/__init__.py`, `addition.py`, `division.py`, `multiplication.py`, `subtraction.py`; `tests/test_calculator.py`
- Day 06: `Day-06-weekly-project/main.py`; `trackers/__init__.py`, `operation.py`, `statistics.py`, `storage.py`; `tests/__init__.py`, `test_operation.py`
- Day 08: `Day-08-Large-File-Streaming-Engine/main.py`; `src/genrator.py`, `processor.py`, `storage.py`
- Day 09: `Day-09-Smart-Function-Manager/main.py`; `decorators/__init__.py`, `manager.py`

</details>

<details>
<summary><strong>Days 10–15 · scientific computing and similarity</strong></summary>

- Day 10: `Day-10-Numpy-Vectorization-Benchmark/main.py`
- Day 11: `Day-11-Pandas-Student-Dataset-Cleaner/main.py`
- Day 12: `Day-12-Matplotlib-Profiling/main.py`
- Day 13: `Day-13-Weekly-Project/analysis.py`, `main.py`, `vectorization.py`, `visualization.py`
- Day 15: `Day-15-Cosine-Similarity-Search-Engine/main.py`

</details>

<details>
<summary><strong>Days 16–25 · linear algebra, optimization, probability and ML</strong></summary>

- Day 16: `Day-16-Matrix-and-Linear-Regression/Project-01-Matrix-Multiplication/Matrix.py`; `Project-02-Linear-Regression/Linear.py`
- Day 17: `Day-17-Sdv-Pca/main.py`
- Day 18: `Day-18-Calculus/main.py`
- Day 19: `Day-19-Optimizers/main.py`
- Day 20: `Day-20-Weekly-project/main.py`
- Day 22: `Day-22-Naive-Bay-Spam-Classifier/main.py`
- Day 23: `Day-23-Loss-Function/main.py`
- Day 24: `Day-24-Entropy/main.py`
- Day 25: `Day-25-Ml-Fundamentals/main.py`

</details>

## Mathematical and algorithmic notes

The equations below correspond to operations found in the source. Library-backed operations are identified as such; they are not presented as hand-written kernels.

### Linear algebra and regression

Day 16 computes a matrix product with `numpy.matmul`:

$$
C_{ij} = \sum_{k=1}^{n} A_{ik}B_{kj}
$$

Its regression script builds a design matrix with an intercept and solves the normal equation using `numpy.linalg.solve`:

$$
\hat{\theta} = (X^\top X)^{-1}X^\top y,\qquad \hat{y}=X\hat{\theta}
$$

The implementation solves the equivalent linear system rather than explicitly calculating a matrix inverse. For a dense design matrix with \(m\) observations and \(p\) parameters, the normal-equation construction is typically \(O(mp^2+p^3)\) time and \(O(mp+p^2)\) storage. The small checked-in example uses one feature plus an intercept and evaluates residuals on its fitting examples.

Day 17 applies a rank-3 SVD reconstruction to a single \(8\times8\) image:

$$
A = U\Sigma V^\top,\qquad A_3=\sum_{i=1}^{3}\sigma_i u_i v_i^\top
$$

It separately fits scikit-learn PCA on the flattened digits dataset, projects 64 features to 10 components, and inverse-transforms a sample. Dense full SVD is typically \(O(mn\min(m,n))\); PCA fit cost depends on the selected solver and data shape, while projection to \(k\) components is typically \(O(Ndk)\) for \(N\) rows and \(d\) input features.

### Gradients and optimization

Day 18 checks the derivative of \(f(x,y)=x^2+3y^2+2xy\). Its numerical estimate uses central differences:

$$
\frac{\partial f}{\partial x_i}\approx
\frac{f(x+h e_i)-f(x-h e_i)}{2h}
$$

For \(d\) coordinates, the check makes \(2d\) function evaluations (here \(d=2\)); the analytic gradient is linear in \(d\) for the shown expression.

Day 19 minimizes the Rosenbrock function with four update variants:

$$
f(x,y)=(1-x)^2+100(y-x^2)^2,\qquad \theta_{t+1}=\theta_t-\eta g_t
$$

Momentum and Adam add running state; Adam uses bias-corrected first and second moments. Each run performs \(T=20{,}000\) two-dimensional updates: \(O(Td)\) computation. The script retains every loss value for plotting, so its recorded-history storage is \(O(T)\), in addition to \(O(d)\) optimizer state. The SGD branch is stochastic and has no fixed random seed.

### Loss and information

Day 23 calculates mean squared error and binary cross-entropy, clipping probabilities before taking logarithms:

$$
\operatorname{MSE}=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2
$$

$$
\operatorname{BCE}=-\frac{1}{n}\sum_{i=1}^{n}
\left[y_i\log(\hat y_i)+(1-y_i)\log(1-\hat y_i)\right]
$$

Both calculations are linear in the number of array entries, \(O(n)\) time and \(O(n)\) temporary storage in this vectorized example.

Day 24 counts English letters, forms empirical distributions, and computes base-2 Shannon entropy. It applies additive smoothing before the directional KL calculation:

$$
H(P)=-\sum_i P_i\log_2 P_i,\qquad
D_{\mathrm{KL}}(P\Vert Q)=\sum_i P_i\log_2\frac{P_i}{Q_i}
$$

For a shared vocabulary of size \(V\), the count, entropy and divergence passes are \(O(L+V)\) time and \(O(V)\) frequency storage for input length \(L\). The source uses \(\alpha=0.01\) smoothing only for KL divergence.

### Text and learning algorithms

Day 15 uses scikit-learn `TfidfVectorizer`, `cosine_similarity`, and NumPy `argsort`; this is a library-backed sparse text workflow, not an in-repository TF-IDF implementation. Ranking \(N\) documents by sorting scores is \(O(N\log N)\) time and \(O(N)\) score/index storage.

Day 22 counts tokens in six hard-coded messages and compares prior-weighted word scores. It is a small Naive Bayes-style demonstration, not a complete trained spam-classification system: its denominator is hard-coded and the scoring is not performed in log space. No maximum-likelihood-estimation (MLE) routine is implemented.

Day 20 evaluates `StandardScaler → PCA → KNeighborsClassifier(n_neighbors=3)` on a stratified holdout split at five component counts. Day 25 evaluates polynomial-feature plus linear-regression pipelines for degrees 1, 3 and 15. The source defines the models and metric; their behavior and scores depend on the experiment and data.

### Data structures and command-line programs

The projects use Python lists for input records, session histories and optimizer loss histories; dictionaries for word counts, class counts, statistics and calculator-operation dispatch; NumPy arrays for numerical examples; Pandas DataFrames for CSV workflows; and a sparse TF-IDF feature matrix from scikit-learn. `BankAccount` is the explicit domain class. There is no custom tree, graph, heap or hash-table implementation; maps and sequences use Python's built-in types.

Interactive or prompt-driven terminal programs include Days 1, 2, 4, 5, 6, 15, and 24. Days 3, 8, 9 and 22 are runnable terminal demonstrations/reports. Days 10–13 and 16–20, 23 and 25 are script-driven experiments or data workflows rather than reusable command-line interfaces.

### Complexity at a glance

| Operation | Time | Additional space | Implementation note |
|---|---:|---:|---|
| Day 02 word counting plus sorted output | \(O(S+U\log U)\) | \(O(S+U)\) | \(S\) input characters, \(U\) unique tokens; normalized text and split words are retained |
| Day 03 full-file log count | \(O(S)\) | \(O(S)\) | \(S\) input characters; `readlines()` retains all lines |
| Day 08 streaming log count | \(O(S)\) | \(O(1)\) counts, plus current line | \(S\) input characters; generator processes records incrementally |
| Dense \(n\times n\) matrix product | \(O(n^3)\) | \(O(n^2)\) output | Day 16 delegates to NumPy |
| Day 18 finite-difference gradient | \(2d\) objective calls | \(O(d)\) | Central difference, two-variable example |
| Day 19 optimizer run | \(O(Td)\) | \(O(T+d)\) | Loss history is retained |
| Day 23 loss evaluation | \(O(n)\) | \(O(n)\) | Vectorized NumPy expressions |
| Day 24 entropy / KL | \(O(L+V)\) | \(O(V)\) | Character-frequency dictionaries and arrays |

These are algorithm-level bounds for the described inputs, not benchmark measurements or guarantees about BLAS/scikit-learn internals.

## Benchmarks and engineering trade-offs

- **Day 10** times list-based and NumPy operations over one million values with `time.perf_counter()`. Dataset creation is timed separately from the operations, and a computation-only total is printed. Timings are machine- and run-dependent; the filtering comparison is not equivalent work: Python builds a filtered list, while NumPy creates a boolean mask.
- **Day 13** compares a Python loop that creates a result list with NumPy multiplication over a one-million-element input. It measures one run without repeated trials or warm-up, and reports a measured speedup rather than a portable fixed number.
- **Day 12** illustrates `cProfile`/`pstats` and uses `timeit` for 1,000 calls to `sum(marks)`; this is a small profiling exercise, not a comparative benchmark suite.
- Array setup cost, data representation, allocation, warm-up, repeated trials and workload equivalence all affect conclusions. The checked-in scripts do not provide a controlled cross-machine benchmark report.

## Quickstart

There is **no root `requirements.txt`**. Use an isolated environment, then install only the dependencies for the project you intend to run. The commands below use the standard-library Day 08 streaming demo as a minimal first run.

```bash
git clone https://github.com/chetanaybuilder/Ai-Ml-Month-01-Python-and-Maths.git
cd Ai-Ml-Month-01-Python-and-Maths
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

Run the streaming demo from its project folder because its input/output paths are relative to the current directory:

```bash
cd Day-08-Large-File-Streaming-Engine
python main.py
```

For a NumPy-backed example, install that project's own manifest and run it from its folder:

```bash
cd ../Day-17-Sdv-Pca
python -m pip install -r requirements.txt
python main.py
```

### Run the existing tests

The repository has two test modules: pytest tests for the calculator package and standard-library `unittest` tests for the study tracker. Run each from its project directory:

```bash
cd ../Day-05-Python-Modules-Packages-Testing
python -m pip install -r requirements-dev.txt
python -m pytest
```

```bash
cd ../Day-06-weekly-project
python -m unittest discover -s tests
```

### Other notable entry points

From the named project directory, install the exact manifest shown and run:

| Project | Install | Execute |
|---|---|---|
| Day 10 vectorization | `python -m pip install -r requirements.txt` | `python main.py` |
| Day 11 student cleaner | `python -m pip install -r requirements.txt` | `python main.py` |
| Day 12 profiling | `python -m pip install -r req.txt` | `python main.py` |
| Day 13 weekly analysis | `python -m pip install -r requirements.txt` | Create `charts/` first, then `python main.py` |
| Day 16 matrix / regression | `python -m pip install -r requirements.txt` | Run the two scripts linked in the Day 16 row above |
| Day 19 optimizers | `python -m pip install -r requirement.txt` | `python main.py` |
| Day 20 Eigenfaces | `python -m pip install -r requirements.txt` | `python main.py` |
| Day 25 polynomial regression | `python -m pip install -r Requirement.txt` | `python main.py` |

Day 20 fetches scikit-learn's Olivetti Faces dataset and may need network access on the first run. Day 12 and Day 19 display Matplotlib figures; a graphical backend may be required.

For Day 13, create the output directory from the Day 13 project folder before launching the program:

```bash
python -c "from pathlib import Path; Path('charts').mkdir(exist_ok=True)"
python main.py
```

## Verified caveats

These are source/tree observations, not fixes made by this README update:

1. **Day 15 input path:** `main.py` opens `data/sentences.txt`, but the tracked file is `sentences.txt` at the project root. As checked in, the script cannot find its input from the project directory without correcting that mismatch. Its print statements are also outside the result loop, so only the last ranked candidate is displayed.
2. **Day 13 output directory:** `visualization.py` saves under `charts/`, but does not create that directory. Create it before running the weekly-project entry point.
3. **Day 25 output mismatch:** `result/bias_variance_tradeoff.png` and `result/mse_scores.txt` are checked in, but the current `main.py` ends after a comment about saving them; it does not contain the corresponding save/write calls. It prints the calculated MSE values.
4. **Day 10 benchmark semantics:** the filtering outputs differ (filtered Python list versus NumPy boolean mask), so treat its timings as a learning exercise, not an apples-to-apples performance claim.
5. **Day 22 probability model:** the toy score uses a fixed denominator; it is intended to illustrate the idea, not to provide calibrated probabilities.
6. **Day 16 evaluation:** the example reports error on the same small observations used for fitting, not held-out generalization error.
7. **Day 03 line total:** the `Total_logs` field counts every line read, including blank lines, while the severity counters only count matching log-level lines.

## Dependencies and project outputs

Dependencies are recorded under each project, with naming differences preserved (`requirements.txt`, `requirements-dev.txt`, `req.txt`, `requirement.txt`, and `Requirement.txt`). Some projects use only the Python standard library. Day 23 and Day 24 import NumPy but do not have a checked-in dependency manifest.

Checked-in outputs include log summaries, plots and experiment results. They are evidence from recorded runs, not reproducible guarantees across versions and machines. The Day 20 dataset is fetched by scikit-learn and is not included in the repository.

## Progression

| Stage | Focus | Days |
|---|---|---|
| Python foundations | CLI, collections, files, OOP, tests, generators and decorators | 1–9 |
| Scientific computing | NumPy timing, Pandas cleaning, profiling and analysis | 10–13 |
| Mathematics into ML | Similarity, matrices, SVD/PCA, gradients, optimizers and Eigenfaces | 15–20 |
| ML concepts | Word-count scoring, losses, entropy and polynomial regression | 22–25 |
| Review | Three recovery days and two documentation milestones | 7, 14, 21, 26–27 |

<p align="center">
  <strong>Learn the parts. Connect the math. Verify the behavior.</strong><br>
  <sub>MONTH 01 · PYTHON / MATHEMATICS / SCIENTIFIC COMPUTING / ML FOUNDATIONS</sub>
</p>

<p align="center">
  <strong>🚀 CHETANAYBUILDER 🚀</strong><br>
  <em>Future AI Founder</em><br>
  <sub>Learning with purpose · building toward what’s next</sub>
</p>
