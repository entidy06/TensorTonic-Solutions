import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    
    val = np.asarray(x, dtype=float)
    n = len(val)
    pmf = np.zeros(n)

    for i in range(n):
        pmf[i] = p if val[i] == 1 else 1 - p

    return {"pmf" : pmf, "mean" : p, "variance" : p * (1 - p)}