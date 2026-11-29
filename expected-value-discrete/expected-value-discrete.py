import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    val = np.asarray(x, dtype=float)
    prob = np.asarray(p, dtype=float)
    n = len(val)
    E = 0

    for i in range(n):
        E += val[i] * prob[i]

    return E 
