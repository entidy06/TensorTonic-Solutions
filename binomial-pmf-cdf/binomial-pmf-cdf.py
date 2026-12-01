import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    P = list(range(k + 1))
    for i in range(k + 1):
        P[i] = math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i))

    pmf = P[k]
    cdf = 0

    for i in range(k + 1):
        cdf += P[i]

    return {"pmf" : pmf, "cdf": cdf}
        
    