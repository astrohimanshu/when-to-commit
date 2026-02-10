import numpy as np

def trial(N: int, r: int) -> bool:
    """
    Run a single trial of the optimal stopping strategy.

    Parameters
    ----------
    N : int
        Total number of candidates.
    r : int
        Number of candidates to observe (training phase).

    Returns
    -------
    bool
        True if the best candidate is selected, False otherwise.
    """
    # Latent candidate quality: 1 (worst) to N (best)
    permutation = np.random.permutation(N) + 1

    # Observation phase
    best_so_far = np.max(permutation[:r])

    # Selection phase
    for candidate in permutation[r:]:
        if candidate > best_so_far:
            return candidate == N  # success only if global best

    return False