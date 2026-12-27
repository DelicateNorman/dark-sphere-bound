"""Independent construction by projection and direct angular-spectrum integration."""

from pathlib import Path
import json
import numpy as np
from scipy.special import roots_legendre, eval_legendre, spherical_jn, j0, j1


def run(row):
    R, n = row["radius"], row["n"]
    q = np.array(row["cosines"]) / 1e7
    z, w = roots_legendre(2 * n + 145)
    w /= 2
    s = np.sqrt(1 - z * z)

    def envelope(x):
        return q[0] + q[1] * (2 * x * x - 1) + q[2] * (8 * x**4 - 8 * x * x + 1)

    def dtheta(k, x):
        return -np.sqrt(1 - x * x) * ((k + 1) / 2) * jac(k - 1, x)

    def jac(degree, x):
        from scipy.special import eval_jacobi

        return eval_jacobi(degree, 1, 1, x)

    L = n * (n + 1)
    tm = np.zeros(len(z), complex)
    te = tm.copy()
    radial = envelope(z) * eval_legendre(n, z)
    azim = envelope(z) * dtheta(n, z) / np.sqrt(L)
    cost = 0
    for k in range(n - 4, n + 5, 2):
        lam = k * (k + 1)
        f = eval_legendre(k, z)
        g = dtheta(k, z)
        u = np.dot(radial, w * f) * (2 * k + 1)
        v = np.dot(azim, w * g) * (2 * k + 1) / lam
        b = spherical_jn(k, R)
        cm = u * (1j) ** (1 - k) * R / (b * lam)
        ce = v * (1j) ** (-k) / b
        tm += cm * g
        te += ce * g
        cost += (abs(cm) ** 2 + abs(ce) ** 2) * lam / (2 * k + 1)
    power = np.dot(w, abs(tm) ** 2 + abs(te) ** 2)
    assert abs(power / cost - 1) < 1e-9
    assert abs(np.dot(w, -s * tm)) < 1e-10
    x = np.cos(np.linspace(0, np.pi, 2 * R + 37))
    y = np.sqrt(1 - x * x)
    t = R * y[:, None] * s
    W = np.exp(1j * R * x[:, None] * z) * w
    # Azimuthal integration in the plane containing the axis and observation point.
    p = 1j * j1(t) * W
    A = p @ (tm * z)
    B = p @ te
    C = (W * j0(t)) @ (-tm * s)
    e1 = max(abs(A * y + C * x - envelope(x) * eval_legendre(n, x)))
    e2 = max(abs(B - envelope(x) * dtheta(n, x) / np.sqrt(L)))
    minimum = min(abs(A) ** 2 + abs(B) ** 2 + abs(C) ** 2) / (
        power * spherical_jn(n, R) ** 2
    )
    print("R, direct errors and sampled minimum", R, e1, e2, minimum)
    assert max(e1, e2) < 1e-9 and minimum > row["per10000"] / 10000


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for row in json.loads(Path("cases.json").read_text()):
        run(row)
