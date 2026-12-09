import numpy as np

hours = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([48, 52, 61, 66, 73], dtype=float)
X = np.column_stack((np.ones(len(hours)), hours))
theta = np.linalg.pinv(X.T @ X) @ X.T @ y
print("Intercept:", theta[0])
print("Slope:", theta[1])
print("Prediction for 6 hours:", theta[0] + theta[1] * 6)
