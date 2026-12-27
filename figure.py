"""Radial and azimuthal components only; visual check, not a certificate."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.special import eval_jacobi, eval_legendre
from pathlib import Path
import json
import runpy


def plot():
    mod = runpy.run_path(str(Path(__file__).with_name("shells.py")))
    cases = json.loads(Path("cases.json").read_text())
    fig, axs = plt.subplots(1, 2, figsize=(9, 3.6), layout="constrained")
    for ax, row, span in zip(axs, [cases[0], cases[-1]], [(0, 90), (74, 90)]):
        R, n = row["radius"], row["n"]
        P = float(mod["verify"](row))
        U = float(mod["radial"](R, n)[1])
        theta = np.linspace(*span, 4000)
        t = np.radians(theta)
        q = row["cosines"]
        g = (q[0] + q[1] * np.cos(2 * t) + q[2] * np.cos(4 * t)) / np.sqrt(P * U)
        a = g * eval_legendre(n, np.cos(t))
        b = (
            g
            * np.sin(t)
            * (n + 1)
            * eval_jacobi(n - 1, 1, 1, np.cos(t))
            / (2 * np.sqrt(n * (n + 1)))
        )
        ax.plot(theta, a * a, color="#c5672d", label="Radial", lw=1)
        ax.plot(theta, b * b, color="#3972a4", label="Azimuthal", lw=1)
        ax.plot(theta, a * a + b * b, color="#036b56", label="Sum", lw=1.7)
        ax.axhline(
            row["per10000"] / 10000, color="#27334a", lw=1.1, ls="--", label="Guarantee"
        )
        ax.set_xlim(*span)
        ax.set_ylim(0, 1.06 * np.max(a * a + b * b) if R == 32 else 1.15)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_xlabel("Polar angle (degrees)")
        ax.set_title(f"R = {R}   ·   n = {n}", loc="left", weight="bold")
    axs[0].set_ylabel("Intensity / average bound")
    axs[0].legend(loc="upper right", frameon=False, ncol=2, fontsize=9)
    fig.savefig("shells.png", dpi=175)


if __name__ == "__main__":
    plot()
