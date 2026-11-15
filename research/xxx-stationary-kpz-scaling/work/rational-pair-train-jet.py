"""Exact source and fused-row residues for the n=2 train spin mark.

Run with: uv run --with sympy python <path-to-this-file>
No floating-point arithmetic, quadrature, or simulation is used.
"""

import sympy as sp


def rational_residue(expression, variable):
    """Residue at variable=0, with every other symbol kept generic."""
    expression = sp.cancel(expression)
    if expression == 0:
        return sp.S.Zero
    numerator, denominator = sp.fraction(expression)
    numerator_order = min(
        monomial[0] for monomial in sp.Poly(numerator, variable).monoms()
    )
    denominator_order = min(
        monomial[0] for monomial in sp.Poly(denominator, variable).monoms()
    )
    pole_order = denominator_order - numerator_order
    if pole_order <= 0:
        return sp.S.Zero
    regular_part = sp.cancel(expression * variable**pole_order)
    return sp.factor(
        sp.diff(regular_part, variable, pole_order - 1).subs(variable, 0)
        / sp.factorial(pole_order - 1)
    )


u, a, b, x, y = sp.symbols("u a b x y")
difference_factor = 1 - (x - y) ** 2
source_weight = (
    -3 * (x - y)
    / ((x + 1) * (x + 2) * (y + 1) * (y + 2) * difference_factor),
    3 / (y * (x + 1) * (x + 2) * (y + 3) * (x - y - 1)),
    -3 * (x - y) / (x * y * (x + 3) * (y + 3) * difference_factor),
)
train_momentum = (u + 1) / (u - 1)
train_energy = 1 / (u * u - 1)


def energy(z):
    return 1 / (2 * z * (z - 1))


for time_order in (1, 2):
    total = sp.S.Zero
    for separation in range(3):
        spatial_weight = (1, -2, 1)[separation]
        for shifted_count in range(3):
            unshifted_count = 2 - shifted_count
            # Exact separate-source degree conditions; omitted sectors vanish.
            if shifted_count * (separation + shifted_count) > time_order:
                continue
            if unshifted_count * (unshifted_count - separation) > time_order:
                continue

            z1 = a + int(shifted_count == 2)
            z2 = b + int(shifted_count >= 1)
            xx, yy = u - z1, u - z2
            p = separation - 2 + shifted_count
            cr = source_weight[shifted_count].subs({x: xx, y: yy})
            mark = cr * (xx - yy) * (
                (p + 1) / (xx * yy) - p / ((xx + 1) * (yy + 1))
            )
            momentum = train_momentum * (z1 - 1) * (z2 - 1) / (z1 * z2)
            phase_energy = energy(z1) + energy(z2) - train_energy
            integrand = sp.factor(
                sp.Rational(1, 4)
                * spatial_weight
                * sp.binomial(2, shifted_count)
                * momentum**separation
                * mark
                * phase_energy**time_order
            )
            # b is the smaller circle in the mixed sector.
            source_integral = rational_residue(
                rational_residue(integrand, b), a
            )
            fused_integral = rational_residue(source_integral, u)
            print(
                (time_order, separation, shifted_count),
                "source integral:",
                source_integral,
                "fused integral:",
                fused_integral,
                flush=True,
            )
            total += fused_integral

    coefficient = sp.factor(
        total * sp.I**time_order / sp.factorial(time_order)
    )
    print(f"Coefficient of t^{time_order}: {coefficient}", flush=True)
