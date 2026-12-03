#importing required libraries
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.pipeline import make_pipeline


#generating artificial values of x using numpy
X = np.linspace(-3,3,100).reshape(-1,1)

#generating random noise
np.random.seed(42)
noise = np.random.normal(0, 3, 100)

#calculating y value using X and random noise
y = X[:, 0] ** 2 + 3 * X[:, 0] + 5 + noise

#splitting the data into training and testing
X_train, X_test, Y_train, Y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

#creating a python list to store all three model complexities and loop
degrees = [1, 3, 15]

#creating an empty dictionary to store the models
models = {}

#creating and training each model
for degree in degrees:
    model = make_pipeline(PolynomialFeatures(degree=degree), LinearRegression())
    model.fit(X_train, Y_train)
    models[degree] = model

#creating a new dictionary to store the prediction of each model
predictions = {}
for degree, model in models.items():
    y_pred = model.predict(X_test)
    predictions[degree] = y_pred

#creating a new dictionary to store the mean squared errors
mse_scores = {}
for degree, y_pred in predictions.items():
    mse_scores[degree] = mean_squared_error(Y_test, y_pred)

#plotting the results
plt.figure(figsize=(10,6))
plt.scatter(X_test, Y_test, color="black",label="original data")
X_curve = np.linspace(-3,3,100).reshape(-1,1)

for degree, model in models.items():
    y_curve = model.predict(X_curve)
    plt.plot(X_curve,y_curve,label=f"degree {degree}")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("bias-variance Tradeoff")
plt.grid(True)
plt.legend()

#displaying mse score for each model
for degree, mse in mse_scores.items():
    print(f"degree {degree} : MSE = {mse:.2f}")

#saving the plot and MSE scores
result_dir = Path(__file__).resolve().parent / "result"
result_dir.mkdir(parents=True, exist_ok=True)
plt.tight_layout()
plt.savefig(result_dir / "bias_variance_tradeoff.png", dpi=150)

with open(result_dir / "mse_scores.txt", "w", encoding="utf-8") as score_file:
    for degree, mse in mse_scores.items():
        score_file.write(f"degree {degree} : MSE = {mse:.2f}\n")

print(f"\nResults saved in: {result_dir}")
plt.show()