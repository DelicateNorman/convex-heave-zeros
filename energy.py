# SPDX-License-Identifier: Apache-2.0
"""Check the energy identity in polar coordinates for the exact example."""

from mpmath import mp

mp.dps = 65


def test(a, k):
    def radial(t):
        c = 2 * a * a * mp.sin(t) / k
        lo = max(a, mp.root(c, 3))
        R = mp.findroot(lambda r: r**3 - a * a * r - c, (lo, lo + a))
        if R < a - mp.mpf("1.e-56"):
            raise ValueError("root branch")
        return R

    def volume(t):
        R = radial(t)
        return a**4 * (
            1 / (2 * R**2) + 1 / (k * k * R**4) + 4 * mp.sin(t) / (3 * k * R**3)
        )

    def boundary(t):
        R = radial(t)
        d = 2 * a * a * mp.cos(t) / (k * (3 * R * R - a * a))
        phi = -a * a * mp.sin(t) / R + a * a * mp.cos(2 * t) / (k * R**2)
        return phi * (d * mp.cos(t) - R * mp.sin(t))

    span = [0, mp.pi / 4, mp.pi / 2]
    lhs = 2 * mp.quad(volume, span)
    rhs = 2 * mp.quad(boundary, span) + 2 * a / (3 * k)
    print(a, k, mp.nstr(lhs, 18), mp.nstr(rhs, 18), mp.nstr(abs(lhs - rhs), 4))
    assert abs(lhs - rhs) < mp.mpf("1e-44")


for a, k in [(1, "0.25"), (1, "1"), (1, "4"), ("2.5", "0.6")]:
    test(mp.mpf(a), mp.mpf(k))
