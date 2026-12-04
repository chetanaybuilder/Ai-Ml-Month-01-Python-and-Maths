# Day 22 — Naive Bayes Spam Classification Example

A short, hand-coded text-classification example that compares spam and normal word counts for a fixed message.

## Overview

The script demonstrates the intuition behind a Naive Bayes classifier using a tiny hard-coded dataset of six messages. It is an educational example, not a general-purpose spam filter.

## What I Learned

- Estimate class priors from message counts.
- Count tokens separately by class.
- Combine prior and token likelihood terms to compare class scores.

## What I Built

`main.py` defines three spam and three normal messages, builds class-specific word counters, and scores the fixed message `"win free prize"`. It multiplies a class prior by a product of adjusted token counts and prints the larger-scoring label. The code uses a hard-coded denominator of 12 and adds one to token counts; this is a simplified calculation rather than a complete, parameterized multinomial Naive Bayes implementation.

## Technical Concepts

- Tokenization by whitespace
- Class priors and word-frequency counts
- Naive conditional-independence scoring
- Add-one adjustment in a toy probability calculation

## Technologies Used

- Python standard library

## Project Structure

```text
Day-22-Naive-Bay-Spam-Classifier/
├── main.py
└── README.md
```

## How to Run

```bash
python main.py
```

No external packages are required. The sample dataset and test message are defined in the source.

## Results and Output

For the hard-coded sample message, the script prints `SPAM`. No model is trained from external data and no output artifact is written.

## Key Takeaways

Class priors and word evidence can be combined into class scores, but probability denominators and smoothing must match the vocabulary and model formulation.

## Next Steps

Use a documented vocabulary and class-conditional denominators, calculate scores in log space, and evaluate on separate labeled examples.
