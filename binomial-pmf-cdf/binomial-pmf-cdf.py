import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    P = list(range(k + 1))
    cdf = 0
    for i in range(k + 1):
        P[i] = math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i))
        cdf += P[i]

    pmf = P[k]

    return {"pmf" : pmf, "cdf": cdf}
        
    