import sys
import os

# ---------------- PATH FIX ----------------
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

# ---------------- MATPLOTLIB BACKEND ----------------
import matplotlib
matplotlib.use("TkAgg")

import numpy as np
import matplotlib.pyplot as plt


# ---------------- SECRETARY LOGIC ----------------
def secretary_trial(N, r):
    perm = np.random.permutation(N) + 1
    best_so_far = np.max(perm[:r])
    for x in perm[r:]:
        if x > best_so_far:
            return x == N
    return False


def simulate(N=100, trials=15000):
    r_vals = np.arange(1, N)
    empirical = []
    theoretical = []

    for r in r_vals:
        wins = sum(secretary_trial(N, r) for _ in range(trials))
        empirical.append(wins / trials)

        harmonic = sum(1 / k for k in range(r, N))
        theoretical.append((r / N) * harmonic)

    return r_vals, np.array(empirical), np.array(theoretical)


# ---------------- RUN ----------------
if __name__ == "__main__":
    N = 100
    trials = 15000

    r_vals, empirical, theoretical = simulate(N, trials)
    r_frac = r_vals / N

    # ensure save directory exists
    save_dir = "results/figures"
    os.makedirs(save_dir, exist_ok=True)
    save_path = os.path.join(save_dir, f"optimal_stopping_N_{N}.png")

    plt.figure(figsize=(9, 5))
    plt.plot(r_frac, empirical, label="Simulation")
    plt.plot(r_frac, theoretical, linestyle="--", label="Theory")
    plt.axvline(1 / np.e, linestyle=":", label="Optimal 1/e ≈ 0.37")

    ymax = max(empirical)
    plt.text(0.12, ymax * 0.6, "Early commitment\n(high regret)", ha="center")
    plt.text(1 / np.e, ymax * 0.95, "Optimal stopping", ha="center", fontweight="bold")
    plt.text(0.75, ymax * 0.6, "Over-waiting\n(best likely missed)", ha="center")

    plt.xlabel("Training fraction (r / N)")
    plt.ylabel("Probability of success")
    plt.title(f"Optimal Stopping Tradeoff (N={N})")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    # SAVE FIRST, THEN SHOW
    plt.savefig(save_path, dpi=300)
    plt.show(block=True)

    print(f"[saved] {save_path}")