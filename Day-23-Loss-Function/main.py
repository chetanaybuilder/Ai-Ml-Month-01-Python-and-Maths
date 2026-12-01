#importing required library
import numpy as np


# ==================================
# DAY 23 - LOSS FUNCTION LAB
# ==================================

# Actual answers
actual = np.array([1, 0, 1])

# Two sets of model predictions
good_predictions = np.array([0.9, 0.2, 0.8])
bad_predictions = np.array([0.3, 0.7, 0.2])


# ==================================
# 1. MEAN SQUARED ERROR (MSE)
# ==================================

def calculate_mse(actual, predicted):

    errors = actual - predicted

    squared_errors = errors ** 2

    mse = np.mean(squared_errors)

    return mse


# ==================================
# 2. BINARY CROSS-ENTROPY
# ==================================

def calculate_cross_entropy(actual, predicted):

    # Avoid log(0)
    epsilon = 1e-15

    predicted = np.clip(predicted, epsilon, 1 - epsilon)

    # Cross-Entropy formula
    loss = -np.mean(
        actual * np.log(predicted)
        + (1 - actual) * np.log(1 - predicted)
    )

    return loss


# ==================================
# 3. CALCULATE LOSSES
# ==================================

good_mse = calculate_mse(actual, good_predictions)
bad_mse = calculate_mse(actual, bad_predictions)

good_ce = calculate_cross_entropy(actual, good_predictions)
bad_ce = calculate_cross_entropy(actual, bad_predictions)


# ==================================
# 4. DISPLAY RESULTS
# ==================================

print("=" * 40)
print("       LOSS FUNCTION LAB")
print("=" * 40)

print("\nGOOD PREDICTIONS")
print("MSE:", round(good_mse, 4))
print("Cross-Entropy:", round(good_ce, 4))

print("\nBAD PREDICTIONS")
print("MSE:", round(bad_mse, 4))
print("Cross-Entropy:", round(bad_ce, 4))

print("\nCOMPARISON")
print("MSE improved:", good_mse < bad_mse)
print("Cross-Entropy improved:", good_ce < bad_ce)

print("=" * 40)