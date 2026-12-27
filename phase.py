"""Compare normalized harmonic recurrence to the common moving phase."""

import numpy as np
from scipy.integrate import quad


def check(n, m, k, theta):
    mu = m * m - 0.25

    def p(ell, t):
        return np.sqrt((ell + 0.5) ** 2 - mu / np.sin(t) ** 2)

    ell = n + k
    x = np.cos(theta)
    b = 1.0
    for i in range(1, m + 1):
        b *= -np.sqrt((2 * i + 1) / (2 * i)) * np.sin(theta)
    a = 0.0
    for j in range(m + 1, ell + 1):
        s = np.sqrt((4 * j * j - 1) / (j * j - m * m))
        r = np.sqrt(
            (2 * j + 1) * ((j - 1) ** 2 - m * m) / ((2 * j - 3) * (j * j - m * m))
        )
        a, b = b, s * x * b - r * a
    v = -np.sqrt((ell * ell - m * m) * (2 * ell + 1) / (2 * ell - 1)) * a + ell * x * b
    z = np.sqrt(np.sin(theta)) * b
    dz = (v + 0.5 * x * b) / np.sqrt(np.sin(theta))
    # Sign at the equator for the standard real polar factors
    even = (ell + m) % 2 == 0
    sign = (-1) ** ((ell + m + 1) // 2)

    def err(d):
        c, s = np.cos(d), np.sin(d)
        if not even:
            c, s = s, -c
        return np.hypot(
            z - sign * 2 * c / np.sqrt(np.pi),
            dz / p(ell, theta) + sign * 2 * s / np.sqrt(np.pi),
        )

    def phase(j):
        return quad(lambda t: p(j, t), np.pi / 2, theta, epsabs=2e-10, epsrel=2e-13)[0]

    exact = phase(ell)
    common = phase(n) + k * (theta - np.pi / 2)
    q = (1 + m * m) / n**2 / np.sin(theta) ** 2
    return (
        err(exact) / (1 / n + q),
        err(common) / (1 / n + q + abs(k) * q * np.sin(theta)),
        err((ell + 0.5) * (theta - np.pi / 2)),
    )


if __name__ == "__main__":
    for n in [192, 1024, 4096]:
        rows = np.array(
            [
                check(n, m, k, t)
                for m in [0, 1, 2, n // 15, n // 8]
                for k in [-7, -2, -1, 0, 3, 8]
                for t in [0.32, 0.75, 1.3, 1.98, 2.79]
            ]
        )
        print(n, len(rows), rows.max(axis=0))
        assert rows[:, :2].max() < 4
