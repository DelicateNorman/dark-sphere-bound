"""Exact angular test and real balls for the radial functions."""

import json
from pathlib import Path
from flint import fmpq as Q, fmpq_poly as Poly, arb, ctx

ctx.prec = 200
x = Poly([0, 1])


def modes(n, g):
    leg = [Poly([1]), x]
    for k in range(1, n + 4):
        leg.append(((2 * k + 1) * x * leg[-1] - k * leg[-2]) / (k + 1))
    y = leg[n]
    d = y.derivative()
    f = g * y
    a = g * d
    modes = []
    for k in range(n + 4, n - 5, -2):
        z = leg[k]
        b = z.derivative()
        u = f[k] / z[k]
        v = a[k - 1] / b[k - 1]
        f -= u * z
        a -= v * b
        modes.append((k, u, v))
    assert f == 0 and a == 0
    return y, d, modes


def radial(r, n):
    # Bessel values from half-integer J. Bound all remaining orders by Parseval.
    t = arb(r)
    vals = [
        (arb.pi() / (2 * t)).sqrt() * t.bessel_j(arb(k) + Q(1, 2))
        for k in range(r + 45)
    ]
    total = sum((2 * k + 1) * s * s for k, s in enumerate(vals))
    top = vals[n] ** 2
    if not (
        all(k == n or s * s < top for k, s in enumerate(vals))
        and 1 - total < (2 * len(vals) + 1) * top
    ):
        raise ValueError("unverified order")
    return vals, top


def verify(data):
    r, n = data["radius"], data["n"]
    target = Q(data["per10000"], 10000)
    assert type(n) is int and n >= 6 and type(r) is int and 0 < target < 1
    q0, q1, q2 = map(Q, data["cosines"])
    if not (q1 < -4 * abs(q2) and q0 + q1 + q2 > 0):
        raise ValueError("bad envelope")
    g = q0 + q1 * (2 * x * x - 1) + q2 * (8 * x**4 - 8 * x * x + 1)
    y, d, coeff = modes(n, g)
    s, top = radial(r, n)
    L = n * (n + 1)
    power = arb(0)
    for k, u, v in coeff:
        b = k * (k + 1)
        power += (arb(u * u * r * r / b) + arb(v * v * b / L)) / (
            (2 * k + 1) * s[k] ** 2
        )
    assert power > 0
    floor = target * power * top
    stack = [(Q(0), Q(1), 0)]
    checked = 0
    while stack:
        a, b, t = stack.pop()
        e = y(a) ** 2 + (1 - a * a) * d(a) ** 2 / L
        if arb(e * g(b) ** 2) > floor:
            checked += 1
        elif t >= 24 or arb(e * g(a) ** 2) < floor:
            raise ValueError("insufficient guarantee")
        else:
            v = (a + b) / 2
            stack.extend([(a, v, t + 1), (v, b, t + 1)])
    print("R, degree, verified fraction, intervals", r, n, target, checked)
    return power


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    rows = json.loads(Path("cases.json").read_text())
    for row in rows:
        verify(row)
    for patch, reason in [
        ({"n": 188}, "unverified order"),
        ({"cosines": [7, -2, -2]}, "bad envelope"),
        ({"per10000": 9300}, "insufficient guarantee"),
    ]:
        try:
            verify(rows[-1] | patch)
        except ValueError as e:
            assert str(e) == reason
            print("rejected", patch, reason)
        else:
            raise AssertionError("erroneous example accepted")
