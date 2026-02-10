import os
import numpy as np
import matplotlib.pyplot as plt


def plot_single_N(
    r_values,
    empirical,
    theoretical,
    N,
    save_dir="results/figures"
):
    os.makedirs(save_dir, exist_ok=True)

    r_frac = r_values / N

    plt.figure(figsize=(8, 5))
    plt.plot(r_frac, empirical, label="Simulation", linewidth=2)
    plt.plot(r_frac, theoretical, "--", label="Theory", linewidth=2)
    plt.axvline(1 / np.e, linestyle=":", color="gray", label="1/e ≈ 0.37")

    plt.xlabel("Training fraction (r / N)")
    plt.ylabel("Probability of success")
    plt.title(f"Optimal Stopping Simulation (N={N})")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    save_path = os.path.join(save_dir, f"single_N_{N}.png")
    plt.savefig(save_path, dpi=300)
    plt.show()

    print(f"[saved] {save_path}")


def plot_multiple_N(
    results_dict,
    save_dir="results/figures"
):
    os.makedirs(save_dir, exist_ok=True)

    plt.figure(figsize=(9, 6))

    for N, (r_values, empirical) in results_dict.items():
        plt.plot(r_values / N, empirical, label=f"N={N}")

    plt.axvline(1 / np.e, linestyle=":", color="black", label="1/e ≈ 0.37")
    plt.xlabel("Training fraction (r / N)")
    plt.ylabel("Probability of success")
    plt.title("Convergence to the 1/e Rule")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    save_path = os.path.join(save_dir, "multi_N_convergence.png")
    plt.savefig(save_path, dpi=300)
    plt.show()
    print(f"[saved] {save_path}")