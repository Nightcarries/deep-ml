import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round
    X_new = np.array(X)
    theta_raw = np.linalg.pinv(X_new)@y
    theta = np.round(theta_raw, 4)
    return theta