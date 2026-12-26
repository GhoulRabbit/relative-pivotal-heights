# Copyright (c) 2026 Zirun Nie. All rights reserved.
"""Finite examples for the constructions, using only the Python standard library.

This checks group calculations and small systems of characters. It does not
verify the categorical equivalences or the obstruction theory used in the paper.
"""
from itertools import product, combinations
from math import gcd, lcm


def verify_heisenberg(n):
    elements = list(product(range(n), repeat=3))
    def mul(x, y):
        a, b, c = x
        u, v, w = y
        return ((a+u) % n, (b+v) % n, (c+w+a*v) % n)
    def power(x, k):
        y = (0, 0, 0)
        for _ in range(k):
            y = mul(x, y)
        return y
    s = (1, 0, 0)
    t = (0, 1, 0)
    z = (0, 0, 1)
    assert mul(s, t) == mul(mul(t, s), z)
    assert all(mul(x, z) == mul(z, x) for x in elements)
    even = [w for w in elements if w[0] % 2 == w[1] % 2 == 0]
    for w in even:
        assert power(w, n//2) == power(z, (n//2)*w[2])
    print(f"Heisenberg mod {n}: {len(elements)} elements, {len(even)} even representatives passed")


def verify_planes(p, order):
    # p = -1 mod order. Model the anisotropic plane by F_p[i], i^2=-1.
    assert order >= 4 and order & (order-1) == 0
    assert p % order == order-1
    def mul(x, y):
        a, b = x
        c, d = y
        return ((a*c-b*d) % p, (a*d+b*c) % p)
    def power(x, k):
        a = (1, 0)
        for _ in range(k):
            a = mul(a, x)
        return a
    def norm(x):
        return (x[0]**2 + x[1]**2) % p
    all_points = list(product(range(p), repeat=2))
    z = next(x for x in all_points if norm(x) == 1 and
             power(x, order) == (1, 0) and power(x, order//2) != (1, 0))
    # Any Lagrangian in P+P is a graph of an anti-isometry, since P has no
    # nonzero isotropic vectors. All anti-isometries have the form c*x or
    # c*conj(x), with norm(c)=-1.
    cands = [(c, conjugate) for c in all_points if norm(c) == p-1 for conjugate in (False, True)]
    for i in range(1, order):
        a = power(z, i)
        b = power(a, 3)
        def stable(c, conjugate):
            aa = (a[0], -a[1]) if conjugate else a
            return mul(c, aa) == mul(b, c)
        fixed = sum(stable(c, k) for c, k in cands)
        assert bool(fixed) == (order // gcd(i, order) <= 4)
        assert a != (1, 0) and b != (1, 0)
    print(f"Planes at p={p}, N={order}: {len(cands)} graphs checked against all {order-1} nonidentity powers")


def verify_blocks():
    count = 0
    for r, n in [(1, 4), (2, 8), (3, 16), (6, 128), (None, 1)]:
        for m in range(1, 6):
            for size in range(m+1):
                for selected in combinations(range(m), size):
                    best = None
                    for powers in product(range(2), repeat=m-1):
                        # All signs are allowed for the auxiliary involutions.
                        if any(i in selected and powers[i-1] for i in range(1, m)):
                            continue
                        for chi in range(n):
                            if 0 in selected and (1+sum(powers)+chi) % 2:
                                continue
                            slope = n // gcd(n, 2*chi)
                            if best is None or slope < best:
                                best = slope
                    expected = (2**r if r is not None else None) if size == m else 1
                    assert best == expected
                    count += 1
    # In the simultaneous modular realization the variable character has
    # order dividing eight, and each auxiliary line has order eight.
    for r in (1, 2, None):
        for m in range(1, 4):
            for size in range(m+1):
                for selected in combinations(range(m), size):
                    best = None
                    for x in product(range(8), repeat=m):
                        if any(i in selected and x[i] for i in range(1, m)):
                            continue
                        if 0 in selected and (4 + sum(x[1:]) + (2**r*x[0] if r else 0)) % 8:
                            continue
                        slope = lcm(*(8 // gcd(8, 2*a) for a in x))
                        if best is None or slope < best:
                            best = slope
                    expected = (2**r if r is not None else None) if size == m else 1
                    assert best == expected
                    count += 1
    for r in range(1, 64):
        n = 2 ** (2*r+3)
        assert 8 * (2**r)**2 == n
    print(f"Character equations: {count} labeled selections checked, plus 63 modular exponents")


if __name__ == "__main__":
    for n in (4, 8):
        verify_heisenberg(n)
    for p, order in [(3, 4), (7, 8), (31, 16), (31, 32), (127, 64), (127, 128)]:
        verify_planes(p, order)
    verify_blocks()
