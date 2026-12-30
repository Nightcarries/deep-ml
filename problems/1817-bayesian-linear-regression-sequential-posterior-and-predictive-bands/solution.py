import numpy as np

def posterior(X, y, m0, S0, sigma2):
    line_var = (X.T @ X)/sigma2
    S0_inv = np.linalg.inv(S0)
    SN = np.linalg.inv(S0_inv + line_var)
    line_wt = (X.T @ y)/sigma2
    mN = SN @ (S0_inv@m0 + line_wt)
    return mN, SN

def sequential_posterior(X, y, m0, S0, sigma2):
    N,D = X.shape
    m, S = m0.copy(), S0.copy()
    means = np.zeros((N, D))
    for n in range(N):
        x_n = X[n:n+1]
        y_n = y[n:n+1]
        m, S = posterior(x_n, y_n, m, S, sigma2)
        means[n] = m
    return m, S, means

def predictive(X_test, mN, SN, sigma2):
    N_test = X_test.shape[0]
    mean = np.zeros(N_test)
    var = np.zeros(N_test)
    for i in range(N_test):
        x = X_test[i]               
        mean[i] = x @ mN            
        var[i] = sigma2 + (x @ SN @ x)  
    return mean, var
