import numpy as np

def theoretical_success_probability(N: int, r: int) -> float:
    """
    Compute the theoretical probability of success for given N and r.

    Uses the exact harmonic-sum expression.

    P(r) = (r / N) * sum_{k=r}^{N-1} (1 / k)
    """
    harmonic_sum = sum(1 / k for k in range(r, N))
    return (r / N) * harmonic_sum


def asymptotic_probability(r_over_N: float) -> float:
    """
    Asymptotic approximation for large N.

    P ≈ x * ln(1 / x), where x = r / N
    """
    if r_over_N <= 0:
        return 0.0
    return r_over_N * np.log(1 / r_over_N)