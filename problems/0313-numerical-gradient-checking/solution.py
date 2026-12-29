import numpy as np

def numerical_gradient_check(f, x, analytical_grad, epsilon=1e-7):
    """
    Perform numerical gradient checking using centered finite differences.
    
    Args:
        f: A function that takes a numpy array and returns a scalar
        x: numpy array, the point at which to check gradient
        analytical_grad: numpy array, the analytically computed gradient
        epsilon: float, small value for finite difference approximation
    
    Returns:
        tuple: (numerical_grad, relative_error)
    """
    x = np.array(x)
    numerical_grad = np.zeros_like(x)
    for idx in np.ndindex(x.shape):
        x_front = x.copy()
        x_back = x.copy()
        x_front[idx] += epsilon
        x_back[idx] -= epsilon
        numerical_grad[idx] = (f(x_front) - f(x_back))/(2*epsilon)
    n = np.linalg.norm(numerical_grad)
    a = np.linalg.norm(analytical_grad)
    t = np.linalg.norm(analytical_grad-numerical_grad)
    return (numerical_grad, t/(n+a)) if (n+a) != 0 else (numerical_grad, 0) 





