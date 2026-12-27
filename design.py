"""Numerical seeds only; no rigorous guarantees. Different optimizers may give different seeds."""

import numpy as np
from scipy.special import spherical_jn, eval_legendre
from scipy.optimize import minimize


def design(R, D=3):
    j = spherical_jn(np.arange(2 * R + 2), R)
    n = np.argmax(abs(j))
    L = n * (n + 1)
    x, w = np.polynomial.legendre.leggauss(n + 2 * D + 2)

    def basis(x):
        return np.cos(2 * np.arccos(x[:, None]) * np.arange(D + 1))

    def deriv(k, x):
        return k * (eval_legendre(k - 1, x) - x * eval_legendre(k, x)) / (1 - x * x)

    C = np.zeros((D + 1, D + 1))
    for k in range(n - 2 * D, n + 2 * D + 1, 2):
        lam = k * (k + 1)
        u = (w * eval_legendre(n, x) * eval_legendre(k, x)) @ basis(x) * (2 * k + 1) / 2
        v = (
            (w * (1 - x * x) * deriv(n, x) * deriv(k, x))
            @ basis(x)
            * (2 * k + 1)
            / (2 * lam)
        )
        C += (np.outer(u, u) * R**2 / lam + np.outer(v, v) * lam / L) / (
            (2 * k + 1) * j[k] ** 2
        )
    X = np.cos(np.linspace(0.00001, np.pi / 2, 8000))
    E = (2 * n + 1) * (eval_legendre(n, X) ** 2 + (1 - X * X) * deriv(n, X) ** 2 / L)
    A = basis(X) * np.sqrt(E[:, None])
    C *= (2 * n + 1) * j[n] ** 2
    sol = minimize(
        lambda q: q @ C @ q,
        np.r_[1.0, np.zeros(D)],
        jac=lambda q: 2 * C @ q,
        method="SLSQP",
        constraints=dict(type="ineq", fun=lambda q: A @ q - 1, jac=lambda q: A),
    )
    print(R, n, sol.success, 1 / sol.fun, np.round(sol.x, 7))


if __name__ == "__main__":
    for R in (32, 96, 192):
        design(R, 2)
