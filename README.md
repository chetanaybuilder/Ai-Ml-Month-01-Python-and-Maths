<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-3d-tesseract.svg">
    <img src="assets/hero-3d-tesseract.svg" alt="AI / ML Engineering Month 01: Python and Mathematics" width="100%">
  </picture>

  <br>
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=17&duration=2600&pause=650&color=00F5D4&center=true&vCenter=true&width=900&lines=Python+internals+%E2%86%92+numerical+computing;Linear+algebra+%E2%86%92+optimization+%E2%86%92+ML;Understand+the+math.+Implement+the+idea.+Measure+the+result." alt="Animated learning-path typing banner">

  <br>
  <img src="https://img.shields.io/badge/Python-43%20source%20files-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="43 Python source files">
  <img src="https://img.shields.io/badge/Study%20path-27%20days-7B2CBF?style=for-the-badge" alt="27 day study path">
  <img src="https://img.shields.io/badge/Tests-pytest%20%2B%20unittest-00A98F?style=for-the-badge" alt="pytest and unittest">
  <img src="https://img.shields.io/badge/Focus-first%20principles-00F5D4?style=for-the-badge" alt="First principles focus">
</div>

<div align="center">

# AI / ML Engineering · Month 01

### Python and Mathematics

**From Python internals to the mathematics behind machine-learning workflows.**

`27 DAY FOLDERS` &nbsp;·&nbsp; `43 PYTHON FILES` &nbsp;·&nbsp; `22 PROJECT DAYS` &nbsp;·&nbsp; `2 TEST MODULES`

</div>

> **Inventory note:** this repository contains 27 day folders, not 27 total files. The tracked checkout has 117 files after the four visual assets in this update: 43 Python files, 27 day-level READMEs, data, manifests, tests, and generated artifacts.

<div align="center">
  <img src="assets/divider-neon-pulse.svg" alt="" width="100%">
</div>

## Mission

Month 01 builds the fundamentals that sit underneath applied AI/ML: Python control flow, collections, modules, file handling, numerical arrays, linear algebra, derivatives, optimization, probability, and small model workflows. The emphasis is on seeing the moving parts—not hiding the implementation behind a single high-level API.

The projects are independent exercises rather than one installable application. Days 7, 14, and 21 are review/rest entries; Days 26 and 27 are documentation milestones. There is no root dependency manifest.

<div align="center">
  <table>
    <tr>
      <td align="center"><b>01 · FOUNDATIONS</b><br>Python, CLI, files, tests</td>
      <td align="center"><b>02 · COMPUTING</b><br>NumPy, Pandas, profiling</td>
      <td align="center"><b>03 · MATHEMATICS</b><br>Matrices, gradients, information</td>
      <td align="center"><b>04 · ML WORKFLOWS</b><br>Features, PCA, KNN, regression</td>
    </tr>
  </table>
</div>

<div align="center">
  <img src="assets/divider-neon-pulse.svg" alt="" width="100%">
</div>

## System architecture

These are learning layers, not a single imported application pipeline. The uppermost ML layer represents several independent experiments; there is no directory or package named `capstone`.

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/architecture-3d-pipeline.svg">
    <img src="assets/architecture-3d-pipeline.svg" alt="Four-layer isometric diagram from Python and benchmarks through linear algebra and optimization to ML experiments" width="100%">
  </picture>
</div>

| Layer | Concrete examples | Source evidence |
|---|---|---|
| Python internals & benchmarks | CLI input, dictionaries, OOP, packages, JSON, generators, decorators, timing | Days 1–13 |
| Linear algebra & matrix engine | Matrix product, normal equation, SVD, PCA projections | Days 16–17 |
| Calculus, optimization & probability | Central differences, Rosenbrock updates, losses, entropy, KL divergence | Days 18–19, 23–24 |
| Applied ML experiments | TF-IDF similarity, PCA+KNN faces, toy word scoring, polynomial regression | Days 15, 20, 22, 25 |

<div align="center">
  <img src="assets/divider-neon-pulse.svg" alt="" width="100%">
</div>

## 27-day engineering matrix

Complexities are algorithm-level bounds; library internals, data shape, and selected backends may change practical costs. **N/A** means the day contains documentation rather than executable code.

<details open>
<summary><strong>Expand the complete module / algorithm / complexity matrix</strong></summary>

| Day | Real module(s) / files | Core algorithm or math | Time complexity | Key takeaway |
|---:|---|---|---|---|
| 01 | [`Number.py`](Day-01-Number-guessing-game/Number.py) | Random integer guessing, bounded attempts, input validation | O(A + I) reads; O(A) guess history | A is accepted guesses and I is invalid retries; invalid input does not consume an attempt. |
| 02 | [`text_analyzer.py`](Day-02-Word-Frequency-Analyzer/text_analyzer.py) | Punctuation removal, lowercase normalization, dictionary frequency counts and sorted output | O(S + U log U); O(S + U) space | A dictionary provides simple word counts; sorting is a separate cost. |
| 03 | [`main.py`](Day-03-Log-file-parser-and-json-reporter/main.py), `app.log`, `summary.json` | Whole-file severity counting and JSON serialization | O(B) time, O(B) memory | `readlines()` retains the full file; `Total_logs` includes blank lines. |
| 04 | [`main.py`](Day-04-Bank-Account-Management-OOP/main.py) | `BankAccount`; deposit/withdraw validation; `__str__`, `__repr__`, `__eq__`, `__len__` | O(1) per balance operation; equality O(name length) | Encapsulate state changes and reject nonpositive transactions or overdrafts. |
| 05 | [`main.py`](Day-05-Python-Modules-Packages-Testing/main.py), `calculator/{addition,subtraction,multiplication,division}.py`, `tests/test_calculator.py` | Four arithmetic functions selected through an operation dictionary | O(1) per arithmetic operation | Package boundaries and pytest parameterization make simple behaviors easy to verify. |
| 06 | [`main.py`](Day-06-weekly-project/main.py), `trackers/{operation,statistics,storage}.py`, `tests/test_operation.py`, `data/session.json` | JSON-backed session CRUD and aggregation by subject | O(n) per load/save or statistics pass | Split CLI, operations, storage, and summary logic; tests use temporary JSON files. |
| 07 | [`README.md`](Day-07-rest-day/README.md) | Review/rest milestone; no executable module | N/A | Deliberate consolidation day, not an implementation folder. |
| 08 | [`main.py`](Day-08-Large-File-Streaming-Engine/main.py), `src/{genrator,processor,storage}.py`, `data/sample.log` | Generator-based line reading, severity counts, JSON output | O(B) time; O(max line size) working memory | Streaming avoids retaining the whole log; the source filename is spelled `genrator.py`. |
| 09 | [`main.py`](Day-09-Smart-Function-Manager/main.py), `decorators/manager.py` | `@monitor` decorator with per-function closure counter and `functools.wraps` | O(1) wrapper overhead plus wrapped function and printed payload | A closure keeps state per decorated function while preserving metadata. |
| 10 | [`main.py`](Day-10-Numpy-Vectorization-Benchmark/main.py) | Python loops vs NumPy add, multiply, square, filter, and sum over 1,000,000 values | O(N) per operation; O(N) result storage | Dataset setup is timed separately; filtering compares different output shapes (list vs boolean mask). |
| 11 | [`main.py`](Day-11-Pandas-Student-Dataset-Cleaner/main.py), `data/messy_student.csv` | Strip, deduplicate, coerce, range-check, impute, group and export | Mostly O(N) row passes; groupby cost depends on Pandas | Cleaning policy is explicit; invalid/missing values are replaced with column means. |
| 12 | [`main.py`](Day-12-Matplotlib-Profiling/main.py), `data/data.txt` | Parse values, draw a bar chart, profile `sum`, and time repeated calls | Parsing O(N); benchmark O(RN) for R repetitions | Demonstrates `cProfile`, `pstats`, and `timeit`; this is not a comparative benchmark suite. |
| 13 | [`analysis.py`](Day-13-Weekly-Project/analysis.py), [`main.py`](Day-13-Weekly-Project/main.py), [`vectorization.py`](Day-13-Weekly-Project/vectorization.py), [`visualization.py`](Day-13-Weekly-Project/visualization.py), `data/dataset.csv` | Pandas sales aggregates, one Python/NumPy timing comparison, charts | Row passes O(N); groupby and plotting library-dependent | The script expects a pre-created `charts/` directory; the timing is one run without warm-up. |
| 14 | [`README.md`](Day-14-Rest-Day/README.md) | Review/rest milestone; no executable module | N/A | Consolidates the first scientific-computing projects. |
| 15 | [`main.py`](Day-15-Cosine-Similarity-Search-Engine/main.py), [`sentences.txt`](Day-15-Cosine-Similarity-Search-Engine/sentences.txt) | scikit-learn TF-IDF, cosine similarity, NumPy ranking | Fit roughly linear in corpus tokens; ranking O(M log M) | The script currently expects `data/sentences.txt`, but the tracked file is at the project root; its output loop prints only one match. |
| 16 | [`Project-01-Matrix-Multiplication/Matrix.py`](Day-16-Matrix-and-Linear-Regression/Project-01-Matrix-Multiplication/Matrix.py), [`Project-02-Linear-Regression/Linear.py`](Day-16-Matrix-and-Linear-Regression/Project-02-Linear-Regression/Linear.py) | NumPy matrix multiply; normal-equation least squares via `numpy.linalg.solve` | Dense multiply O(n³); normal equation O(mp² + p³) | Solves the linear system rather than explicitly inverting; residuals are in-sample. |
| 17 | [`main.py`](Day-17-Sdv-Pca/main.py), `svd_pca_comparison.png` | Rank-3 SVD image reconstruction; PCA from 64 to 10 digit features | SVD O(mn min(m,n)); PCA solver-dependent | SVD is applied to one 8×8 image; PCA is fit to flattened digits and inverse-transformed. |
| 18 | [`main.py`](Day-18-Calculus/main.py) | Analytical gradient vs central finite-difference estimate | 2d objective calls; O(d) storage | `np.allclose` checks floating-point agreement at one fixed point. |
| 19 | [`main.py`](Day-19-Optimizers/main.py) | Gradient descent, stochastic component update, Momentum and Adam on Rosenbrock | O(Td) time; O(T+d) stored history/state | 20,000 iterations per optimizer; SGD is unseeded and plotted losses are retained. |
| 20 | [`main.py`](Day-20-Weekly-project/main.py), [`results/`](Day-20-Weekly-project/results/) | StandardScaler → PCA → 3-neighbor KNN on Olivetti Faces | PCA solver-dependent; KNN inference depends on selected backend (brute-force baseline O(QNd)) | Stratified 75/25 split; evaluates 5 component counts and saves sample/accuracy plots. |
| 21 | [`README.md`](Day-21-Rest/README.md) | Review/rest milestone; no executable module | N/A | Consolidates the linear algebra and optimization projects. |
| 22 | [`main.py`](Day-22-Naive-Bay-Spam-Classifier/main.py) | Tiny hand-counted Naive Bayes-style word score with add-one adjustment | O(T + Q) time; O(V) counters | Six hard-coded messages and a fixed denominator; not a complete trained classifier or MLE implementation. |
| 23 | [`main.py`](Day-23-Loss-Function/main.py) | Mean squared error and clipped binary cross-entropy | O(N) time and temporary space | Shows two losses on fixed NumPy arrays; epsilon clipping avoids `log(0)`. |
| 24 | [`main.py`](Day-24-Entropy/main.py) | ASCII-letter counts, Shannon entropy, additively smoothed KL divergence | O(L + V) time; O(V) frequency storage | KL is directional and uses α=0.01 smoothing; empty letter-only input raises `ValueError`. |
| 25 | [`main.py`](Day-25-Ml-Fundamentals/main.py), `Requirement.txt`, `result/` | PolynomialFeatures + LinearRegression for degrees 1, 3, 15; held-out MSE | Feature construction O(Nd); fitting solver-dependent | Prints held-out MSE and writes the comparison plot and scores beneath `result/`. |
| 26 | [`README.md`](Day-26-Repository-Review-and-Cleanup/README.md) | Documentation/repository review; no executable module | N/A | Review milestone; it does not refactor application code. |
| 27 | [`README.md`](Day-27-Month-01-Final-Review/README.md) | Month-end retrospective; no executable module | N/A | Summary and future direction, not a capstone program. |

**Symbols:** A = accepted attempts, I = invalid retries, B = input bytes/characters, S = input characters, U = unique words, N = rows/values, n = matrix dimension, m = observations, p = parameters, d = feature dimension, T = optimizer steps, L = letters, V = vocabulary, Q = queries, M = documents.

</details>

<div align="center">
  <img src="assets/divider-neon-pulse.svg" alt="" width="100%">
</div>

## First-principles math

The diagrams are explanatory visuals. The formulas below describe computations present in source; library-backed routines are explicitly called out. There is **no maximum-likelihood-estimation (MLE) implementation** in this repository.

<details>
<summary><strong>Linear algebra · least squares · PCA</strong></summary>

### Matrix multiplication — Day 16

`Matrix.py` delegates the small example to `numpy.matmul`. For compatible matrices:

$$
C_{ij}=\sum_{k=1}^{r}A_{ik}B_{kj}
$$

Dense square multiplication takes \(O(n^3)\) arithmetic operations and stores an \(n\times n\) output.

### Least-squares regression — Day 16

The code adds a column of ones, then solves the normal-equation system with `numpy.linalg.solve`:

$$
\hat{\theta}=(X^\top X)^{-1}X^\top y,\qquad \hat{y}=X\hat{\theta}
$$

The inverse is mathematical notation for the solution; the implementation solves \((X^\top X)\hat\theta=X^\top y\). With \(m\) rows and \(p\) parameters, forming and solving the dense system is typically \(O(mp^2+p^3)\) time and \(O(mp+p^2)\) storage. The example uses one feature plus an intercept and reports error on the fit examples.

### SVD and principal components — Day 17 (and PCA in Day 20)

The rank-3 reconstruction is:

$$
A=U\Sigma V^\top,\qquad
A_3=\sum_{i=1}^{3}\sigma_i u_i v_i^\top
$$

For centered observations \(X_c=X-\mu\), PCA projects onto the first \(k\) learned components:

$$
Z=X_cW_k,\qquad \widehat X=ZW_k^\top+\mu
$$

Day 17 applies SVD directly to one digit image, and scikit-learn PCA to flattened 64-feature samples with \(k=10\). Day 20 uses PCA as a preprocessing step; the exact fitting cost depends on scikit-learn's selected solver.

</details>

<details>
<summary><strong>Calculus · gradient descent · adaptive updates</strong></summary>

### Gradient check — Day 18

For \(f(x,y)=x^2+3y^2+2xy\), the source returns the analytic partial derivatives:

$$
\nabla f(x,y)=
\begin{bmatrix}
2x+2y\\
6y+2x
\end{bmatrix}
$$

The numerical central difference for coordinate \(i\) is:

$$
\frac{\partial f}{\partial x_i}\approx
\frac{f(x+h e_i)-f(x-h e_i)}{2h}
$$

It evaluates two perturbed points per coordinate and compares the arrays with `np.allclose`; the script checks one input, \([2,3]\), with \(h=10^{-5}\).

### Rosenbrock optimizers — Day 19

The objective and generic gradient-descent update are:

$$
f(x,y)=(1-x)^2+100(y-x^2)^2,\qquad
\theta_{t+1}=\theta_t-\eta g_t
$$

Momentum in the source uses \(v_t=0.9v_{t-1}+g_t\). Adam uses \(\beta_1=0.9\), \(\beta_2=0.999\), bias correction, and \(\epsilon=10^{-8}\):

$$
m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\quad
v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2
$$

$$
\hat m_t=\frac{m_t}{1-\beta_1^t},\quad
\hat v_t=\frac{v_t}{1-\beta_2^t},\quad
\theta_{t+1}=\theta_t-\eta\frac{\hat m_t}{\sqrt{\hat v_t}+\epsilon}
$$

The SGD branch randomly chooses one of two objective-gradient components; it is unseeded. Each optimizer retains 20,000 losses for its plot.

</details>

<details>
<summary><strong>Loss · entropy · KL divergence · text similarity</strong></summary>

### Loss functions — Day 23

$$
\operatorname{MSE}=\frac{1}{N}\sum_{i=1}^{N}(y_i-\hat y_i)^2
$$

$$
\operatorname{BCE}=-\frac{1}{N}\sum_{i=1}^{N}
\left[y_i\log(\hat y_i)+(1-y_i)\log(1-\hat y_i)\right]
$$

The source clips predictions to \([\epsilon,1-\epsilon]\) with \(\epsilon=10^{-15}\) before evaluating logarithms.

### Character entropy and KL — Day 24

For empirical letter distribution \(P\) and a smoothed comparison distribution \(Q\):

$$
H(P)=-\sum_iP_i\log_2P_i,\qquad
D_{\mathrm{KL}}(P\Vert Q)=\sum_iP_i\log_2\frac{P_i}{Q_i}
$$

The code lowercases and retains only ASCII `a`–`z`, aligns counts on a shared vocabulary, and uses \(\alpha=0.01\) additive smoothing for KL. \(D_{\mathrm{KL}}(P\Vert Q)\) is directional.

### TF-IDF and cosine similarity — Day 15

For document/query vectors \(x\) and \(q\), cosine similarity is:

$$
\operatorname{cos}(q,x)=\frac{q^\top x}{\lVert q\rVert_2\lVert x\rVert_2}
$$

The script delegates feature extraction and pairwise similarity to scikit-learn, then sorts scores with NumPy. It does not hand-implement TF-IDF.

### Naive Bayes-style toy score — Day 22

For class \(c\) and message tokens \(w_j\), the source computes:

$$
\operatorname{score}(c)=P(c)\prod_{j=1}^{Q}\frac{C_c(w_j)+1}{12}
$$

The source computes class priors and multiplies per-token adjusted counts for one fixed message. Its denominator is hard-coded as 12, so this is not a complete multinomial Naive Bayes estimator. No MLE routine or log-probability implementation exists here.

### Synthetic regression data — Day 25

The target values are generated from a quadratic signal plus seeded Gaussian noise:

$$
y=x^2+3x+5+\epsilon,\qquad \epsilon\sim\mathcal{N}(0,3^2)
$$

The script compares polynomial feature degrees \(1,3,15\) after an 80/20 train/test split.

</details>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/math-3d-manifold.svg">
    <img src="assets/math-3d-manifold.svg" alt="Stylized Rosenbrock optimization valley and PCA component projection plane" width="100%">
  </picture>
  <sub>Conceptual motion artwork; not a plot generated from a benchmark run.</sub>
</div>

<div align="center">
  <img src="assets/divider-neon-pulse.svg" alt="" width="100%">
</div>

## Benchmarks & engineering trade-offs

<div align="center">
  <table>
    <tr><th>Experiment</th><th>Measured by source</th><th>How to interpret it</th></tr>
    <tr><td><b>Day 10 · NumPy vectorization</b></td><td>Python and NumPy times for list/array setup and five operations over 1,000,000 values</td><td>Dataset creation is separate from operation totals. Filtering is not equivalent work: a Python result list vs a NumPy boolean mask.</td></tr>
    <tr><td><b>Day 12 · Profiling</b></td><td><code>cProfile</code>, <code>pstats</code>, <code>timeit</code></td><td>Profiles and times repeated <code>sum(marks)</code>; it is an introductory profiling example, not a benchmark suite.</td></tr>
    <tr><td><b>Day 13 · Weekly project</b></td><td>One Python loop vs NumPy multiply on one million integers</td><td>Single run, no warm-up/repeated trials; timing output is machine-dependent.</td></tr>
  </table>
</div>

No portable speedup number is claimed. Allocation, conversion costs, warm-up, data layout and equivalent outputs matter. Day 10 makes setup cost visible but its filter outputs differ; Day 13 constructs its input outside the timed region and measures one pass.

<div align="center">
  <img src="assets/divider-neon-pulse.svg" alt="" width="100%">
</div>

## Quickstart

There is no shared environment or root `requirements.txt`. Run each script from its project directory because many input/output paths are relative to the current working directory.

```powershell
git clone https://github.com/chetanaybuilder/Ai-Ml-Month-01-Python-and-Maths.git
Set-Location Ai-Ml-Month-01-Python-and-Maths
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### First run: standard-library streaming demo

```powershell
Set-Location Day-08-Large-File-Streaming-Engine
py main.py
```

### Tests

The repository includes 5 pytest cases for the calculator and 3 `unittest` cases for the study tracker:

```powershell
Set-Location ..\Day-05-Python-Modules-Packages-Testing
py -m pip install -r requirements-dev.txt
py -m pytest
```

```powershell
Set-Location ..\Day-06-weekly-project
py -m unittest discover -s tests
```

### Vectorization benchmark

```powershell
Set-Location ..\Day-10-Numpy-Vectorization-Benchmark
py -m pip install -r requirements.txt
py main.py
```

### Closest integrated ML experiment: Eigenfaces

Day 20 is the most integrated classification workflow; it is a weekly project, not a package named “capstone.” It fetches scikit-learn's Olivetti Faces dataset and may need network access the first time.

```powershell
Set-Location ..\Day-20-Weekly-project
py -m pip install -r requirements.txt
py main.py
```

### Other entry points and local setup notes

| Day | Manifest | Run notes |
|---:|---|---|
| 11 | `requirements.txt` | `py main.py`; writes `cleaned_student.csv` in the project directory. |
| 12 | `req.txt` | `py main.py`; opens a Matplotlib window and writes `chart.png` and `profile.prof`. |
| 13 | `requirements.txt` | Create `charts/` first, then `py main.py`; visualization writes there. |
| 16 | `requirements.txt` | Run `py Project-01-Matrix-Multiplication\Matrix.py` and `py Project-02-Linear-Regression\Linear.py`. |
| 17 | `requirements.txt` | `py main.py`; digits data is bundled with scikit-learn; saves a comparison PNG. |
| 18 | `requirements.txt` | `py main.py`; checks analytical/numerical gradients. |
| 19 | `requirement.txt` | `py main.py`; Matplotlib opens an interactive plot. |
| 25 | `Requirement.txt` | `py main.py`; prints MSE, writes the plot and score text under `result/`, then opens a Matplotlib window. |

From `Day-13-Weekly-Project`, create the output folder before execution:

```powershell
New-Item -ItemType Directory -Force charts
py main.py
```

## Verified repository caveats

- **Day 15:** `main.py` opens `data/sentences.txt`, but the tracked input is `sentences.txt` at the project root. As checked in, the script cannot find its input from the project directory. Its result print statements are after the loop, so only one ranked match is shown.
- **Day 13:** `visualization.py` saves under `charts/` but does not create that directory.
- **Day 25:** the script writes `result/bias_variance_tradeoff.png` and `result/mse_scores.txt`, then calls `plt.show()`; the display may require a graphical session.
- **Day 3:** `Total_logs` is the number of lines read, including blank lines; severity counters count matching log-level lines.
- **Day 10:** filtering compares a Python list with a NumPy boolean mask, not equivalent result construction.
- **Day 16:** the small regression example reports residuals on the same samples used to fit.
- **Day 19:** SGD's random component selection has no fixed seed.
- **Day 22:** hard-coded denominator and tiny fixed dataset make the classifier a conceptual toy, not a calibrated model.

## Complete source and folder map

This lists the real project files; each `Day-*` directory also contains its linked `README.md`. `src/genrator.py` is intentionally written with that spelling because that is the checked-in filename.

<details>
<summary><strong>Expand the 27-day directory tree</strong></summary>

```text
Day-01-Number-guessing-game/
  Number.py
Day-02-Word-Frequency-Analyzer/
  text_analyzer.py
Day-03-Log-file-parser-and-json-reporter/
  app.log
  main.py
  summary.json
Day-04-Bank-Account-Management-OOP/
  main.py
Day-05-Python-Modules-Packages-Testing/
  .gitignore
  calculator/__init__.py
  calculator/addition.py
  calculator/division.py
  calculator/multiplication.py
  calculator/subtraction.py
  main.py
  requirements-dev.txt
  tests/test_calculator.py
Day-06-weekly-project/
  .gitignore
  data/session.json
  main.py
  requirements.txt
  tests/__init__.py
  tests/test_operation.py
  trackers/__init__.py
  trackers/operation.py
  trackers/statistics.py
  trackers/storage.py
Day-07-rest-day/
  README.md (review only)
Day-08-Large-File-Streaming-Engine/
  data/sample.log
  main.py
  report.json
  requirements.txt
  src/genrator.py
  src/processor.py
  src/storage.py
Day-09-Smart-Function-Manager/
  .gitignore
  decorators/__init__.py
  decorators/manager.py
  main.py
  requirements.txt
Day-10-Numpy-Vectorization-Benchmark/
  .gitignore
  main.py
  requirements.txt
Day-11-Pandas-Student-Dataset-Cleaner/
  .gitignore
  data/messy_student.csv
  main.py
  requirements.txt
Day-12-Matplotlib-Profiling/
  .gitignore
  data/data.txt
  main.py
  req.txt
Day-13-Weekly-Project/
  .gitignore
  analysis.py
  data/dataset.csv
  main.py
  requirements.txt
  vectorization.py
  visualization.py
Day-14-Rest-Day/
  README.md (review only)
Day-15-Cosine-Similarity-Search-Engine/
  main.py
  requirements.txt
  sentences.txt
Day-16-Matrix-and-Linear-Regression/
  Project-01-Matrix-Multiplication/Matrix.py
  Project-02-Linear-Regression/Linear.py
  requirements.txt
Day-17-Sdv-Pca/
  main.py
  requirements.txt
  svd_pca_comparison.png
Day-18-Calculus/
  main.py
  requirements.txt
Day-19-Optimizers/
  main.py
  requirement.txt
Day-20-Weekly-project/
  main.py
  requirements.txt
  results/accuracy_vs_components.png
  results/sample_faces.png
Day-21-Rest/
  README.md (review only)
Day-22-Naive-Bay-Spam-Classifier/
  main.py
Day-23-Loss-Function/
  main.py
Day-24-Entropy/
  main.py
Day-25-Ml-Fundamentals/
  main.py
  Requirement.txt
  result/bias_variance_tradeoff.png
  result/mse_scores.txt
Day-26-Repository-Review-and-Cleanup/
  README.md (documentation only)
Day-27-Month-01-Final-Review/
  README.md (documentation only)

assets/
  architecture-3d-pipeline.svg
  architecture-stack.svg
  divider-neon-pulse.svg
  hero-3d-tesseract.svg
  hero-banner.gif
  hero-banner.png
  math-3d-manifold.svg
  technology-stack.svg
docs/
  hero-poster.png
  index.html
```

</details>

## Visual rendering note

The four new SVGs contain embedded CSS `@keyframes`; the hero, pipeline, manifold and divider retain static shapes/text when motion is unavailable. External SVG rendering is subject to GitHub's image sanitization and browser reduced-motion settings, so CSS animation playback in README image embeds is best-effort, not guaranteed. The repository's existing `assets/hero-banner.gif` remains an animated fallback.

## Stack

<div align="center">
  <img src="assets/technology-stack.svg" alt="Python, NumPy, Pandas, Matplotlib, scikit-learn, pytest and unittest stack" width="88%">
</div>

Python standard library · NumPy · Pandas · Matplotlib · scikit-learn · pytest · unittest

Dependencies are defined per project. There is no root-level dependency lock or single virtual environment specification.

Day 23 and Day 24 import NumPy but do not have checked-in requirement files; Day 22 uses only the standard library. Install dependencies from each project's own manifest where one exists.

<div align="center">
  <strong>CHETANAYBUILDER · Learn the parts. Connect the math. Verify the behavior.</strong>
</div>
