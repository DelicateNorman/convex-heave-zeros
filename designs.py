# SPDX-License-Identifier: Apache-2.0
"""Rational checks for the leading thin designs, not the finite-width roots."""

from fractions import Fraction as Q
import sys


def need(test, label):
    if not test:
        raise ValueError(label)


def multiply(p, q):
    y = [Q(0)] * (len(p) + len(q) - 1)
    for i, v in enumerate(p):
        for j, w in enumerate(q):
            y[i + j] += v * w
    return y


def poly(xs):
    p = [Q(-1)]
    for x in xs:
        p = multiply(p, [-x, Q(1)])
    return p


def val(p, x):
    y = Q(0)
    for a in p[::-1]:
        y = x * y + a
    return y


def verify(xs, p):
    need(
        len(xs) > 0
        and len(xs) == len(set(xs))
        and all(isinstance(x, Q) and 0 < x < 1 for x in xs),
        "distinct targets",
    )
    n = len(xs)
    need(
        len(p) == n + 1 and all(isinstance(x, Q) for x in p) and p[-1] == -1,
        "normalization",
    )
    need(sum(map(abs, p[:-1])) < 1, "tail domination")
    widths = [-sum(p[j:]) for j in range(n + 1)]
    need(all(u > 0 for u in widths), "wetted shape")
    dp = [i * a for i, a in enumerate(p)][1:]
    for x in xs:
        need(val(p, x) == 0 and val(dp, x) != 0, "root and derivative")
    # Certify invertibility by rational elimination, in addition to Vandermonde.
    A = [[x**j for j in range(n)] for x in xs]
    det = Q(1)
    for col in range(n):
        pivot = A[col][col]
        need(pivot != 0, "rank")
        det *= pivot
        for j in range(col + 1, n):
            m = A[j][col] / pivot
            A[j] = [v - m * w for v, w in zip(A[j], A[col])]
    print(n, "targets, determinant", det)
    print("slopes", *p)
    print("nodal widths", *widths, 0)
    if n > 1:
        need(any(a < b for a, b in zip(p, p[1:])), "unexpected concavity")
    print("LEADING DESIGN ONLY")


def controls():
    xs = [Q(1, 8), Q(1, 4)]
    p = poly(xs)
    bad = [
        ([], []),
        ([xs[0]] * 2, p),
        ([Q(0), xs[1]], p),
        ([Q(1), xs[1]], p),
        (xs, p[:-1]),
        (xs, [p[0] + Q(1, 100), *p[1:]]),
        ([Q(3, 4), Q(4, 5)], poly([Q(3, 4), Q(4, 5)])),
    ]
    for x, a in bad:
        try:
            verify(x, a)
        except ValueError:
            continue
        raise ValueError("bad witness accepted")
    print(len(bad), "invalid or out-of-scope designs rejected")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        for xs in [[Q(1, 4)], [Q(1, 8), Q(1, 4)], [Q(1, 2**i) for i in range(3, 8)]]:
            verify(xs, poly(xs))
        controls()
    else:
        xs = [Q(s) for s in sys.argv[1:]]
        verify(xs, poly(xs))
