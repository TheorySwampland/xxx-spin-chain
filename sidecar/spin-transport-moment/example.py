"""Exact finite checks for spin transport.

Move B past D and C to compare the cuts B | CD and AB | CD.
Only finite matrix identities are tested here.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


# Two physical sites and four auxiliary slots, in the order A, C, D, B.
dims = (2, 2, 2, 3, 2, 2)
basis = list(product(*(range(n) for n in dims)))
# In the polynomial basis the squared length of e_r is 1/binom(n-1,r).
inv_norm2 = {u: prod(comb(n - 1, r) for n, r in zip(dims, u)) for u in basis}


class Matrix(dict):
    """Sparse real matrix indexed by pairs of basis tuples."""

    def __add__(self, other):
        out = defaultdict(int, self)
        for key, value in other.items():
            out[key] += value
        return Matrix((k, x) for k, x in out.items() if x)

    def __rmul__(self, scalar):
        return Matrix((k, scalar * x) for k, x in self.items()) if scalar else Matrix()

    def __sub__(self, other):
        return self + (-1) * other

    def __matmul__(self, other):
        rows = defaultdict(list)
        for (j, k), y in other.items():
            rows[j].append((k, y))
        out = defaultdict(int)
        for (i, j), x in self.items():
            for k, y in rows[j]:
                out[i, k] += x * y
        return Matrix((k, x) for k, x in out.items() if x)

    def adj(self):
        return Matrix(((j, i), x * Q(inv_norm2[j], inv_norm2[i]))
                      for (i, j), x in self.items())


I = Matrix({(u, u): 1 for u in basis})


def replace(u, p, r):
    return u[:p] + (r,) + u[p + 1:]


def trace(p, x):
    """Normalized partial trace over a physical site, with its identity restored."""
    out = defaultdict(int)
    for (u, v), t in x.items():
        if u[p] == v[p]:
            for r in range(2):
                out[replace(u, p, r), replace(v, p, r)] += Q(1, 2) * t
    return Matrix((k, t) for k, t in out.items() if t)


def inner(x, y):
    return Q(1, len(basis)) * sum(t * y.get((j, i), 0) for (i, j), t in x.adj().items())


def spin(p):
    """Use (Jx, i Jy, Jz) to keep all matrices real."""
    m = dims[p] - 1
    up = Matrix({(replace(u, p, u[p] + 1), u): m - u[p] for u in basis if u[p] < m})
    down = Matrix({(replace(u, p, u[p] - 1), u): u[p] for u in basis if u[p]})
    assert up.adj() == down
    z = Matrix({(u, u): u[p] - Q(m, 2) for u in basis if 2 * u[p] != m})
    return Q(1, 2) * (up + down), Q(1, 2) * (up - down), z


def dot(a, b):
    return a[0] @ b[0] - a[1] @ b[1] + a[2] @ b[2]


def cross(v, w):
    return Q(1, 4) * (v[1] @ w[0] - v[0] @ w[1])


J = [spin(p) for p in range(len(dims))]
sigma = [tuple(2 * x for x in J[p]) for p in (0, 1)]
bond = dot(J[0], J[1])
current = bond @ J[0][2] - J[0][2] @ bond  # [h_0, S_0^z] = i j_0
A, C, D, B = range(2, 6)
gate = {(p, i): Q(2, dims[i]) * (Q(1, 2) * I + dot(sigma[p], J[i]))
        for p in (0, 1) for i in (A, C, D, B)}


def row(p, order):
    v = I
    for i in order:
        v = gate[p, i] @ v
    return v


def multiply(x, y):
    """Multiply two matrices given by real and imaginary parts."""
    a, b = x
    c, d = y
    return a @ c - b @ d, a @ d + b @ c


def exchange(i):
    # Couple spin 1/2 in B to spin b-1/2 in i. Total spins are b-1 and b.
    b = Q(dims[i], 2)
    total = [x + y for x, y in zip(J[B], J[i])]
    casimir = dot(total, total)
    low = (1 / (2 * b)) * (b * (b + 1) * I - casimir)
    r = I - 2 * low
    assert r.adj() == r and r @ r == I
    assert r @ row(0, (i, B)) == row(0, (B, i)) @ r
    if b > 1:
        # Rapidities (1, 0). Clear the common factor (1 - i b) sqrt(2).
        # The exchange becomes I - i b r and the first gate becomes u + i I.
        u, w = gate[0, B], gate[0, i]
        phase = I, (-b) * r
        assert multiply(phase, (u @ w, w)) == multiply((w @ u, w), phase)
        # Multiply the vector conjugation formula by the invertible Casimir.
        for x, j in zip(J[B], total):
            assert casimir @ (r @ x @ r + x) == (casimir + (1 - b**2) * I) @ j
    return r


def pull(v, x):
    return v.adj() @ x @ v


def direct(order):
    # Trace the first site of the two-site current independently of the lifts.
    return trace(0, pull(row(0, order) @ row(1, order), current))


def split(prefix, s):
    original = prefix + (C, D, B)
    left, right = prefix + (B,), (C, D)
    v, vl, vr = row(1, original), row(1, left), row(1, right)
    assert vr @ vl == s @ v @ s.adj()
    assert row(1, original[::-1]) == v.adj()
    r = [trace(1, pull(vl, x)) for x in sigma[1]]
    t = [trace(1, pull(vr.adj(), x)) for x in sigma[1]]
    # Return both lifts to the original coordinates before tracing site 1.
    f, g = [pull(s, pull(vr.adj(), cross(sigma[1], y))) for y in (r, t)]
    front = pull(s, direct(left))
    back = pull(s, direct(right[::-1]))
    assert pull(v, f) == front and g == back

    # Compare all coefficients of (J_V - zeta tr)(F - zeta G).
    mixed = trace(1, f)
    assert mixed == pull(s, cross(t, r)) and mixed
    z0 = trace(1, pull(v, f))
    z1 = -1 * (trace(1, pull(v, g)) + mixed)
    z2 = trace(1, g)
    assert z0 == trace(1, front) and not z1 and z2 == trace(1, back)

    # The dual pairing is a polynomial in xi = conjugate(zeta).
    x = z0 + mixed + z2
    y = v @ x @ v.adj()
    assert [inner(z, x) for z in (z0, z1, z2)] == [
        inner(f, y), -inner(g, y) - inner(f, x), inner(g, x)]
    # Squared difference for xi = (3 - 4i)/5, with E_V computed separately.
    diff = y - Q(3, 5) * x
    energy = inner(x, x - Q(3, 5) * trace(1, pull(v, x)))
    assert inner(diff, diff) + Q(16, 25) * inner(x, x) == 2 * energy
    return z0, z2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    assert current == cross(sigma[1], sigma[0])
    assert inner(current, current) == Q(1, 8)
    s = exchange(C) @ exchange(D)
    assert s != s.adj()
    print("OK  auxiliary exchange and vector conjugation (x, y, z)")
    short, reverse = split((), s)
    long, shifted = split((A,), s)
    assert not short and inner(long, long) == Q(1, 8)
    assert shifted == reverse and inner(reverse, reverse) == Q(16, 243)
    print("OK  two-site traces, phase coefficients and dual pairing")
    print("OK  reverse source cancels, squared norm before subtraction = 16/243")
