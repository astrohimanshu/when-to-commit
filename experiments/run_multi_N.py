import sys
import os

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.simulation import simulate_for_fixed_N
from src.plotting import plot_multiple_N

if __name__ == "__main__":
    N_values = [20, 50, 100, 300]
    trials = 30000

    results = {}

    for N in N_values:
        r_values, empirical, _ = simulate_for_fixed_N(N, trials)
        results[N] = (r_values, empirical)

    plot_multiple_N(results)
