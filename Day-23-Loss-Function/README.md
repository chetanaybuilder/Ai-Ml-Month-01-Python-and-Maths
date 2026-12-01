Day 23 — Loss Function Lab

A beginner-friendly Machine Learning project implementing Mean Squared Error (MSE) and Binary Cross-Entropy (BCE) from scratch using Python and NumPy.

Overview

Loss functions measure how far a model’s predictions are from the actual answers.

In this project, I implemented two important loss functions and compared their behaviour using good and bad predictions.

Concepts Learned

* Maximum Likelihood Estimation (MLE)
* Gaussian Distribution and MSE
* Bernoulli Distribution and Cross-Entropy
* Negative Log-Likelihood
* Prediction errors and loss minimisation
* NumPy arrays and mathematical operations

Loss Functions Implemented

1. Mean Squared Error (MSE)

MSE calculates the average of squared prediction errors.

Formula:

[
MSE = \frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2
]

2. Binary Cross-Entropy (BCE)

BCE measures how well predicted probabilities match actual binary labels.

Formula:

[
BCE=-\frac{1}{n}\sum_{i=1}^{n}
[y_i\ln(p_i)+(1-y_i)\ln(1-p_i)]
]

Technologies Used

* Python
* NumPy

Project Structure

Day-23-Loss-Function-Lab/
│
├── main.py
└── README.md

Example Results

Loss Function	Good Predictions	Bad Predictions
MSE	0.0300	0.4900
Binary Cross-Entropy	0.1446	1.2284

Lower loss indicates better predictions for the corresponding objective.

Key Takeaways

* MSE is commonly used for regression.
* Binary Cross-Entropy is commonly used for binary classification.
* MSE is connected to Gaussian likelihood under a fixed-variance assumption.
* Binary Cross-Entropy is connected to Bernoulli likelihood.
* Minimising negative log-likelihood helps models learn better predictions.

How to Run

Install NumPy:

pip install numpy

Run the project:

python main.py

⸻

Day 23 of my AI/ML learning journey.

Learning the mathematics behind Machine Learning, implementing algorithms independently, and building a stronger foundation in AI.