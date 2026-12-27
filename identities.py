# SPDX-License-Identifier: Apache-2.0
"""Exact identities for the convex one-zero family."""

import sympy as s

x, y, a, k = s.symbols("x y a k", positive=True)
r2 = x * x + y * y
psi = a * a * x / r2 + 2 * a * a * x * y / (k * r2**2)
phi = -a * a * y / r2 + a * a * (x * x - y * y) / (k * r2**2)


def zero(expr, tag):
    if s.factor(s.together(expr)) != 0:
        raise ValueError(tag)
    print(tag)


zero(psi.diff(x) - phi.diff(y), "stream x")
zero(psi.diff(y) + phi.diff(x), "stream y")
zero(phi.diff(y).subs(y, 0) + k * phi.subs(y, 0), "free surface")
zero(phi.diff(x, 2) + phi.diff(y, 2), "harmonic")
D = s.sqrt(a**4 + 8 * a * a * y / k)
g = (a * a + D) / 2 - y * y
zero((psi / x).subs(x, s.sqrt(g)) - 1, "body streamline")
zero(
    ((phi.diff(y) - 1) * g.diff(y) - 2 * x * phi.diff(x)).subs(x, s.sqrt(g)),
    "normal speed",
)
zero(g.diff(y, 2) + 2 + 8 * a**4 / (k * k * D**3), "strict concavity")
# Two distinct positive values for the explicit family; difference quotient.
z, t = s.symbols("z t")


def diff_poly(b):
    def f(u):
        return u - a * a / u - s.I * a * a / (b * u**2)

    return s.cancel(t**2 * (f(t) - f(z)) / (t - z))


test = s.factor(s.resultant(diff_poly(1), diff_poly(2), t))
if not test:
    raise ValueError("unexpected common factor")
print("example resultant", test)
