# Day 15 — TF-IDF and Cosine-Similarity Search

A command-line text retrieval exercise that vectorizes a sentence collection and ranks it against a user query.

## Overview

The project introduces a vector-space approach to text search using scikit-learn's TF-IDF representation and cosine similarity.

## What I Learned

- Convert text documents into sparse TF-IDF vectors.
- Transform a query using a fitted vectorizer.
- Compare vectors with cosine similarity and sort scores to obtain ranking indices.

## What I Built

`main.py` opens `data/sentences.txt`, fits a `TfidfVectorizer`, prompts for a query, computes similarities, and sorts sentence indices by score. The repository currently stores `sentences.txt` at the project root and does not contain the expected `data/` directory, so the input must be copied to the expected path before running the unchanged script. The current print statements are indented outside the ranking loop, so only the last item from the selected top-five indices is displayed.

## Technical Architecture

```mermaid
flowchart LR
    FILE["data/sentences.txt"] --> V["Fit TF-IDF vectorizer"]
    V --> DOCS["Document feature matrix"]
    QUERY["User query"] --> TRANSFORM["Transform in same feature space"]
    V --> TRANSFORM
    DOCS --> COS["Cosine similarity"]
    TRANSFORM --> COS
    COS --> SORT["Sort scores"]
    SORT --> PRINT["Print selected candidate"]
```

## Technical Concepts

- Text preprocessing and TF-IDF
- Sparse feature matrices
- Cosine similarity
- NumPy sorting and ranking

## Technologies Used

- Python
- NumPy
- scikit-learn (`TfidfVectorizer`, `cosine_similarity`)

## Project Structure

```text
Day-15-Cosine-Similarity-Search-Engine/
├── main.py
├── requirements.txt
├── sentences.txt
└── README.md
```

The checked-in tree above is accurate. The `data/sentences.txt` path opened by `main.py` is not present until the input is copied as shown below.

## How to Run

From this directory, create the runtime copy expected by `main.py`.

PowerShell:

```powershell
New-Item -ItemType Directory -Force data | Out-Null
Copy-Item .\sentences.txt .\data\sentences.txt
```

macOS/Linux:

```bash
mkdir -p data
cp sentences.txt data/sentences.txt
```

Then install the dependencies and start the search:

```bash
python -m pip install -r requirements.txt
python main.py
```

Enter a text query when prompted.

## Results and Output

The script prints the selected sentence and its similarity score to the terminal. It does not save results. Because of the current indentation, it displays one result rather than the five indicated by the heading.

## Key Takeaways

TF-IDF provides a simple numeric representation for text, and cosine similarity can rank documents by direction in feature space. Output-loop placement matters: a correct ranking calculation does not guarantee that all ranked results are shown.

## Next Steps

Resolve the input-path mismatch in the implementation, move the result-printing statements into the ranking loop, handle empty or out-of-vocabulary queries, and add tests for ranking behavior.
