English Character Distribution Analyzer

A small Python and NumPy project that analyzes character frequencies in two English text samples and compares their probability distributions using Information Theory.

Overview

This project explores how characters are distributed across two English text samples.

It calculates:

* Character frequency
* Character probability distributions
* Shannon Entropy
* KL (Kullback–Leibler) Divergence

The goal is to understand how Information Theory can be implemented using Python and NumPy.

Features

* Accepts two English text samples from the user.
* Converts text to lowercase.
* Filters out spaces, numbers, and punctuation.
* Counts character occurrences using Python dictionaries.
* Creates a shared character vocabulary.
* Converts frequencies into probability distributions.
* Calculates entropy for both texts.
* Calculates KL divergence using additive smoothing.
* Displays results in the terminal.

Mathematical Concepts

1. Shannon Entropy

Measures the uncertainty in a probability distribution.

[
H(P)=-\sum_i P(x_i)\log_2 P(x_i)
]

2. KL Divergence

Measures the difference between two probability distributions.

[
D_{KL}(P|Q)=\sum_i P(x_i)\log_2\frac{P(x_i)}{Q(x_i)}
]

A KL divergence of zero means the two distributions are identical.

Technologies Used

* Python
* NumPy
* Information Theory

Installation

Install NumPy:

pip install numpy

Clone the repository:

git clone YOUR_REPOSITORY_URL

Navigate into the project directory:

cd English-Character-Analyzer

Run the program:

python main.py

How It Works

1. Takes two English text samples.
2. Normalizes both samples.
3. Counts the frequency of each character.
4. Creates a shared vocabulary.
5. Converts character counts into probabilities.
6. Calculates entropy.
7. Applies additive smoothing for KL divergence.
8. Calculates and displays KL divergence.

Learning Outcomes

Through this project, I practiced:

* Python dictionaries and loops.
* Sets and set operations.
* List comprehensions.
* NumPy arrays and vectorized operations.
* Probability distributions.
* Shannon Entropy.
* KL Divergence.
* Handling zero probabilities through additive smoothing.

Future Improvements

* Compare more than two text samples.
* Analyze word-frequency distributions.
* Visualize character distributions.
* Experiment with different smoothing values.

Author

Built as part of my AI/ML learning journey to understand the mathematical foundations of Machine Learning through practical Python projects.