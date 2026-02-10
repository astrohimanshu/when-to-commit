import numpy as np
from src.secretary import trial
from src.theory import theoretical_success_probability

def simulate_for_fixed_N(
    N: int,
    trials: int = 20000
):
    """
    Monte Carlo simulation of success probabilities for all r in [1, N).

    Returns
    -------
    r_values : np.ndarray
    empirical : np.ndarray
    theoretical : np.ndarray
    """
    r_values = np.arange(1, N)
    empirical = np.zeros(N - 1)
    theoretical = np.zeros(N - 1)

    for idx, r in enumerate(r_values):
        successes = sum(trial(N, r) for _ in range(trials))
        empirical[idx] = successes / trials
        theoretical[idx] = theoretical_success_probability(N, r)

    return r_values, empirical, theoretical
