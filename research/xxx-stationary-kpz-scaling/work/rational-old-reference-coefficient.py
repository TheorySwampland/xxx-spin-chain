"""Directed exact leading source polynomial for one old-reference overlap.

Run with: uv run --with sympy python <path-to-this-file>
Only exact rational and polynomial operations are used.
"""

import sympy as s

V, k = s.symbols("V k")
q0 = -s.Integer(12) / (V + 2)
q1 = s.Integer(2) / (V + 1)
qv = V**2 * (V - 1) / ((V + 2) * (V + 1))
S1 = q0 + k * q1
K12 = qv * (
    q0 * (-1 / (V + 3) + k / (V + 1))
    + k * q1 * (-1 / (V + 2) + k / V)
)
K21 = qv * (
    q0 * (1 / (V + 1) - k / (V + 3))
    + q1 * (1 / V - k / (V + 2))
)
detK = (k - 1) ** 2 * S1 * qv - (k - 1) * (S1 * K21 + qv * K12)
NQtop = (V + 1) * (V + 2) ** 2 / (12 * V**4 * (V - 1) ** 2)
count = s.factor(s.limit((V + 1) * s.cancel(NQtop * detK), V, -1))
print("Res at V=-1 of Q(v) Res_train(detM) / Delta(z), v=0:", count)
print("Counting Hessian with k^(M-ell)=k^-3:", s.diff(k**-3 * count, k, 2).subs(k, 1))

a = s.symbols("a1:4")
vandermonde_squared = s.prod(a[j] - a[i] for i in range(3) for j in range(i + 1, 3)) ** 2
source_residue = s.Poly(vandermonde_squared, *a).coeff_monomial(s.prod(x**2 for x in a))
normalization = 1 / (s.Integer(2) ** 4 * s.factorial(4) ** 2)
kernel_coefficient = s.Rational(1, 2) * s.prod(s.factorial(j) for j in range(1, 6)) / 2**4
endpoint_limit = s.Rational(1, 6)
# ell*r=3 gives -1; the b=0 mixed factor gives another -1.
rational_coefficient = normalization * kernel_coefficient * endpoint_limit
time_residue = -s.Rational(1, 4)
generating_M0 = s.factor(rational_coefficient * source_residue * time_residue * k**-3 * count)
spin_m1 = s.simplify(2 * s.diff(generating_M0, k, 2).subs(k, 1))
print("Unshifted Vandermonde residue:", source_residue)
print("Rational prefactor:", rational_coefficient)
print("[t^2] generating M=0, one labelled ell=3,r=1 sector:", generating_M0)
print("[t^2] spin m=1, one labelled sector:", spin_m1)
print("[t^2] spin m=1, remaining-source sector sum:", 4 * spin_m1)
assert s.cancel(count - (k - 1) * (k**2 - 20*k + 39) / 6) == 0
assert s.cancel(generating_M0 - 5 * (k - 1) * (k**2 - 20*k + 39) / (1024 * k**3)) == 0
assert spin_m1 == -s.Rational(195, 128)
