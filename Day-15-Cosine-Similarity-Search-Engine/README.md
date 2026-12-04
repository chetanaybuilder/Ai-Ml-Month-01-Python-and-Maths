# Day 15 — TF-IDF and Cosine-Similarity Search

A command-line text retrieval exercise that vectorizes a sentence collection and ranks it against a user query.

## Overview

The project introduces a vector-space approach to text search using scikit-learn's TF-IDF representation and cosine similarity.

## What I Learned

- Convert text documents into sparse TF-IDF vectors.
- Transform a query using a fitted vectorizer.
- Compare vectors with cosine similarity and sort scores to obtain ranking indices.

## What I Built

`main.py` reads non-empty lines from `sentences.txt`, fits a `TfidfVectorizer`, prompts for a query, computes similarities, and sorts sentence indices by score. The current print statements are indented outside the ranking loop, so only the last item from the selected top-five indices is displayed. The source calculates the ranking but does not print all five results.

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

## How to Run

From this directory:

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

Move the result-printing statements into the loop, handle empty or out-of-vocabulary queries, and add tests for ranking behavior.
