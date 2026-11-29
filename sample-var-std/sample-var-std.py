import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    a = np.asarray(x, dtype=float)
    n = len(a)
    mean = np.mean(a)
    total = 0
    for i in range(n):
        total += np.square(a[i] - mean)

    s_square = float(total / (n - 1))

    return { "variance": s_square, "standard_deviation" : np.sqrt(s_square)}