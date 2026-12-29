import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    if method == "batch":
        for _ in range(n_epochs):
            weights = weights - learning_rate*(2/len(y))*(X.T@((X @weights) - y))
        return weights
    if method == "stochastic":
        for _ in range(n_epochs):
            for i in range(len(y)):
                X_new = X[i:i+1]
                y_new = y[i:i+1]
                weights = weights - learning_rate*2*(X_new.T@((X_new @weights) - y_new))
        return weights
    if method == "mini_batch":
        for _ in range(n_epochs):
            for start in range(0, len(y), batch_size):
                X_b = X[start:start+batch_size]
                y_b = y[start:start+batch_size]
                weights = weights - learning_rate*(2/len(y_b))*(X_b.T@((X_b @weights) - y_b))
        return weights








