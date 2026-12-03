Day 25 — Bias–Variance Tradeoff Simulation

📌 Project Overview

This project demonstrates the Bias–Variance Tradeoff using Polynomial Regression and Scikit-learn.

The goal is to understand how model complexity affects learning, prediction accuracy, underfitting and overfitting.

I generated a synthetic dataset with a quadratic relationship and trained three polynomial regression models with different degrees: 1, 3 and 15.

🎯 Learning Objectives

* Understand synthetic dataset generation.
* Learn training and testing data splitting.
* Understand Polynomial Regression.
* Train multiple ML models.
* Make predictions using unseen data.
* Evaluate models using Mean Squared Error (MSE).
* Visualize underfitting and overfitting.
* Understand the Bias–Variance Tradeoff.

🧠 Dataset

Generated a synthetic dataset using:

[
y = 2x^2 + 3x + 5 + noise
]

Dataset configuration:

* 100 samples
* X range: -3 to 3
* Random noise: Mean = 0, Standard Deviation = 3
* Training data: 80%
* Testing data: 20%

⚙️ Models

Three polynomial regression models were created:

Model	Polynomial Degree	Expected Behaviour
Model 1	1	Underfitting
Model 2	3	Balanced fit
Model 3	15	Potential overfitting

🔬 Project Workflow

1. Imported NumPy, Matplotlib and Scikit-learn.
2. Generated synthetic quadratic data.
3. Split the dataset into training and testing sets.
4. Created three polynomial regression models.
5. Trained the models using .fit().
6. Generated predictions using .predict().
7. Evaluated predictions using Mean Squared Error.
8. Visualized all three models using Matplotlib.
9. Compared training and testing errors.

📊 Key Concepts Learned

1. Bias

Error caused by a model being too simple to capture the underlying pattern.

2. Variance

How sensitive a model is to changes in its training data.

3. Underfitting

When a model fails to learn the underlying relationship.

4. Overfitting

When a model learns the training data too closely, including random noise, and may perform poorly on unseen data.

5. Mean Squared Error (MSE)

Measures the average squared difference between actual and predicted values.

🛠️ Technologies Used

* Python
* NumPy
* Matplotlib
* Scikit-learn

💡 Key Takeaway

A more complex model is not always a better model.

The objective of Machine Learning is not simply to fit the training data perfectly, but to learn patterns that generalize well to unseen data.

Day 25 completed — Bias–Variance Tradeoff Simulation.