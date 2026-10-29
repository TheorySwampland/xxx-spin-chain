# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact local Pauli algebra for the Q3-current Hessian.

Run with uv run research/xxx-stationary-kpz-scaling/work/local-current-algebra.py.
The calculation uses rational coefficients and the exact symbol I throughout.
It does not evolve a state or approximate a thermodynamic scaling limit.
"""

from collections import defaultdict
import json

from sympy import I, Rational, conjugate, expand


SIZE = 9
AXES = "XYZ"
IDENTITY = ("I",) * SIZE


def add(*polynomials):
    result = defaultdict(lambda: 0)
    for polynomial in polynomials:
        for word, coefficient in polynomial.items():
            result[word] += coefficient
    return {
        word: expand(coefficient)
        for word, coefficient in result.items()
        if expand(coefficient) != 0
    }


def scale(polynomial, factor):
    return {
        word: expand(factor * coefficient)
        for word, coefficient in polynomial.items()
        if factor * coefficient != 0
    }


def pauli_word(*site_axes):
    word = ["I"] * SIZE
    for site, axis in site_axes:
        if word[site % SIZE] != "I":
            raise ValueError("Repeated site: multiply operators explicitly.")
        word[site % SIZE] = axis
    return {tuple(word): 1}


def multiply(left, right):
    result = defaultdict(lambda: 0)
    for left_word, left_coefficient in left.items():
        for right_word, right_coefficient in right.items():
            word = []
            phase = 1
            for left_axis, right_axis in zip(left_word, right_word):
                if left_axis == "I":
                    word.append(right_axis)
                elif right_axis == "I":
                    word.append(left_axis)
                elif left_axis == right_axis:
                    word.append("I")
                else:
                    word.append(
                        next(axis for axis in AXES if axis not in (left_axis, right_axis))
                    )
                    phase *= I if left_axis + right_axis in ("XY", "YZ", "ZX") else -I
            result[tuple(word)] += left_coefficient * right_coefficient * phase
    return {
        word: expand(coefficient)
        for word, coefficient in result.items()
        if expand(coefficient) != 0
    }


def commutator(left, right):
    return add(multiply(left, right), scale(multiply(right, left), -1))


def inner(left, right):
    # Distinct Pauli words are orthonormal for the normalized product trace.
    return expand(
        sum(conjugate(coefficient) * right.get(word, 0) for word, coefficient in left.items())
    )


def dot(first, second):
    return scale(
        add(*(pauli_word((first, axis), (second, axis)) for axis in AXES)),
        Rational(1, 4),
    )


def bond(site):
    return dot(site, site + 1)


def chirality(site):
    """S_site dot (S_site+1 cross S_site+2)."""
    return scale(commutator(bond(site), bond(site + 1)), I)


def cross_dot(site):
    """(S_site cross S_site+1) dot (S_site+2 cross S_site+3)."""
    return add(
        multiply(dot(site, site + 2), dot(site + 1, site + 3)),
        scale(multiply(dot(site, site + 3), dot(site + 1, site + 2)), -1),
    )


def current_three(site, four_spin_factor=1):
    return add(scale(bond(site), Rational(1, 2)), scale(cross_dot(site - 1), four_spin_factor))


def main():
    h_open = add(*(bond(site) for site in range(SIZE - 1)))
    q3_open = add(*(chirality(site) for site in range(SIZE - 2)))
    magnetization = scale(
        add(*(pauli_word((site, "Z")) for site in range(SIZE))), Rational(1, 2)
    )
    site = 4
    density = chirality(site - 1)
    density_derivative = scale(commutator(h_open, density), I)
    current_difference = add(current_three(site - 1), scale(current_three(site), -1))
    alternate_difference = add(
        current_three(site - 1, 2), scale(current_three(site, 2), -1)
    )
    spin_current = scale(
        add(
            pauli_word((site, "X"), (site + 1, "Y")),
            scale(pauli_word((site, "Y"), (site + 1, "X")), -1),
        ),
        Rational(1, 4),
    )
    q3_squared = multiply(q3_open, q3_open)
    local_d = cross_dot(site - 1)

    h_ring = add(*(bond(site) for site in range(SIZE)))
    h_next = add(*(dot(site, site + 2) for site in range(SIZE)))
    d_sum = add(*(cross_dot(site) for site in range(SIZE)))
    q3_ring = add(*(chirality(site) for site in range(SIZE)))
    q4 = add(h_ring, scale(h_next, -Rational(1, 2)), scale(d_sum, -2))
    q4_orthogonal = add(q4, scale(h_ring, -1))
    total_current_three = add(scale(h_ring, Rational(1, 2)), d_sum)

    result = {
        "continuity_residual_terms": len(add(density_derivative, scale(current_difference, -1))),
        "double_D_alternative_residual_terms": len(
            add(density_derivative, scale(alternate_difference, -1))
        ),
        "tau_h_Q3_squared": inner(bond(site), q3_squared),
        "tau_D_Q3_squared": inner(local_d, q3_squared),
        "tau_j3_Q3_squared": inner(current_three(site), q3_squared),
        "tau_j3_M_squared": inner(current_three(site), multiply(magnetization, magnetization)),
        "tau_D_H_squared": inner(local_d, multiply(h_open, h_open)),
        "tau_jm_M_Q3": inner(spin_current, multiply(magnetization, q3_open)),
        "tau_D_squared": inner(local_d, local_d),
        "tau_h_H_squared": inner(bond(site), multiply(h_open, h_open)),
        "H_Q3_commutator_terms": len(commutator(h_ring, q3_ring)),
        "H_Q4_commutator_terms": len(commutator(h_ring, q4)),
        "Q4_orthogonal_norm_per_site": inner(q4_orthogonal, q4_orthogonal) / SIZE,
        "Q4_orthogonal_H_overlap_per_site": inner(q4_orthogonal, h_ring) / SIZE,
        "Q4_orthogonal_J3_overlap_per_site": inner(q4_orthogonal, total_current_three) / SIZE,
    }
    print(json.dumps({key: str(value) for key, value in result.items()}, indent=2))


if __name__ == "__main__":
    main()
