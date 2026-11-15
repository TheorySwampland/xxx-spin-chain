"""Exact certificate for rational-negative-anchor-growth.md.

Run with: uv run --no-project --with sympy python <this file>
No quadrature, simulation, or floating-point arithmetic is used.
"""

import sympy as sp


r, x, y, b, u = sp.symbols("r x y b u", real=True)
sqrt13 = sp.sqrt(13)
r_exact = (sqrt13 - 1) / 6
beta_squared = r_exact - sp.Rational(1, 4)
energy = (1 - 2 * b) / (b * (b + 1) * (b - 1) * (b - 2))
critical = sp.together(sp.diff(energy, b)).as_numer_denom()[0]
assert sp.simplify(critical - 2 * (3 * b**4 - 6 * b**3 + 2 * b**2 + b - 1)) == 0
assert sp.simplify(
    (3 * b**4 - 6 * b**3 + 2 * b**2 + b - 1).subs(b, x + sp.Rational(1, 2))
    - (3 * x**4 - sp.Rational(5, 2) * x**2 - sp.Rational(9, 16))
) == 0

g = 1 / r + 1 / (r + 1 - 2 * x) - 1 / (r + 1 + 2 * x) - 1 / (r + 4 - 4 * x)
gamma_squared = (4 * r - 1) / (r**2 * (r + 2)**2)
denominator = r**2 * (r + 2)**2 * (r + 1 - 2 * x)**2 * (r + 4 - 4 * x)**2 * (r + 1 + 2 * x)**2
polynomial = (
    (4752 * r + 5616) * x**6
    - (12816 * r + 8784) * x**5
    + (17412 * r - 8052) * x**4
    + (384 * r + 12648) * x**3
    - (6408 * r + 1476) * x**2
    - (2196 * r + 1800) * x
    + 1205 * r + 916
)
identity = sp.together(
    gamma_squared - (r - x**2) * g**2 / 4
    - (2 * x - 1)**2 * polynomial / (81 * denominator)
).as_numer_denom()[0]
assert sp.rem(identity, 3 * r**2 + r - 1, r) == 0
assert sp.simplify(gamma_squared.subs(r, r_exact) - (13 * sqrt13 - 35) / 18) == 0

# Every Bernstein coefficient is > 40. The deliberately coarse rational
# enclosure 18/5 < sqrt(13) < 361/100 makes the sign certificate elementary.
radical_lower = sp.Rational(18, 5)
radical_upper = sp.Rational(361, 100)
assert radical_lower**2 < 13 < radical_upper**2
edges = [-sp.Rational(2, 3), 0, sp.Rational(1, 3), sp.Rational(2, 3)]
polynomial_exact = sp.expand(polynomial.subs(r, r_exact))
for left, right in zip(edges, edges[1:]):
    transformed = sp.Poly(sp.expand(polynomial_exact.subs(x, left + (right - left) * u)), u)
    powers = [transformed.nth(j) for j in range(7)]
    coefficients = [
        sp.expand(sum(powers[j] * sp.binomial(k, j) / sp.binomial(6, j) for j in range(k + 1)))
        for k in range(7)
    ]
    for coefficient in coefficients:
        rational_part = coefficient.coeff(sqrt13, 0)
        radical_part = coefficient.coeff(sqrt13, 1)
        endpoint = radical_lower if radical_part >= 0 else radical_upper
        assert rational_part + radical_part * endpoint > 40
    print(f"Bernstein certificate on [{left}, {right}]: all 7 coefficients > 40")

f = 2 * y / ((y**2 + sp.Rational(1, 4)) * (y**2 + sp.Rational(9, 4)))
beta = sp.sqrt(beta_squared)
assert sp.simplify(sp.diff(f, y).subs(y, beta)) == 0
lam = 4 * sqrt13 * beta / (r_exact**2 * (r_exact + 2)**2)
assert sp.simplify(sp.diff(f, y, 2).subs(y, beta) + lam) == 0
ratio = b * (b - 1) / ((b - 2) * (b + 1))
assert sp.simplify(sp.diff(ratio, b) / ratio - 2 * energy) == 0
ratio_star = r_exact / (r_exact + 2)
assert sp.simplify(ratio.subs(b, sp.Rational(1, 2) + sp.I * beta) - ratio_star) == 0
assert sp.simplify((1 + ratio_star) / (1 - ratio_star) - (r_exact + 1)) == 0
print("Critical value, contour maximum, curvature, and full-spin nonzero amplitude: exact checks passed")
