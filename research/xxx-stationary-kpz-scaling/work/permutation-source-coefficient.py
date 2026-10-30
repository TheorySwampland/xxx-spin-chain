"""Exact marked-cycle interference for the open five-site XXX chain.

Run with: uv run python work/permutation-source-coefficient.py

The Hamiltonian is H = (P_01 + P_12 + P_23 + P_34)/2, up to
the scalar -1.  The normalized source is a traceless one-site A with
tr(A**2)/d = 1, at the central site x = y = 2 (zero-based).

All operations are integer or rational.  This calculates one finite Taylor
coefficient; it is not a numerical time-evolution or transport calculation.
"""

from fractions import Fraction
from math import comb, factorial


SIZE = 5
ORDER = 12
SOURCE = 2
IDENTITY = tuple(range(SIZE))


def compose(left, right):
    """Permutation convention P_left P_right = P_(left o right)."""
    return tuple(left[right[index]] for index in range(SIZE))


def inverse(permutation):
    return tuple(permutation.index(index) for index in range(SIZE))


def cycle_partition(permutation):
    seen = set()
    partition = []
    for start in range(SIZE):
        if start in seen:
            continue
        block = set()
        current = start
        while current not in seen:
            seen.add(current)
            block.add(current)
            current = permutation[current]
        partition.append(block)
    return partition


generators = []
for site in range(SIZE - 1):
    generator = list(IDENTITY)
    generator[site], generator[site + 1] = generator[site + 1], generator[site]
    generators.append(tuple(generator))

# N_m(pi) counts ordered words of length m in the adjacent transpositions.
word_count = [{IDENTITY: 1}]
for length in range(ORDER):
    next_count = {}
    for permutation, multiplicity in word_count[-1].items():
        for generator in generators:
            product = compose(generator, permutation)
            next_count[product] = next_count.get(product, 0) + multiplicity
    word_count.append(next_count)

signed_count = {1: 0, 3: 0, 5: 0}
print("m  marked three-cycle-count sum  marked one-cycle-count sum")
for left_length in range(ORDER + 1):
    right_length = ORDER - left_length
    row = {1: 0, 3: 0, 5: 0}
    for left, left_count in word_count[left_length].items():
        left_inverse = inverse(left)
        marked_left = left_inverse[SOURCE]
        for right, right_count in word_count[right_length].items():
            partition = cycle_partition(compose(left_inverse, right))
            if any(marked_left in block and SOURCE in block for block in partition):
                row[len(partition)] += left_count * right_count
    # i**m (-i)**n is real because m+n is even.
    phase = -1 if (left_length - right_length) % 4 == 2 else 1
    for cycles in signed_count:
        signed_count[cycles] += phase * comb(ORDER, left_length) * row[cycles]
    print(left_length, row[3], row[1])

denominator = 2**ORDER * factorial(ORDER)
print("Signed count by number of cycles:", signed_count)
print("Off-diagonal coefficient as a function of local dimension d:")
for cycles in (3, 1):
    coefficient = Fraction(signed_count[cycles], denominator)
    print(f"  {coefficient} * d**({cycles - SIZE})")
spin_half = sum(
    Fraction(signed_count[cycles], denominator * 2 ** (SIZE - cycles))
    for cycles in (3, 1)
)
print("d=2 coefficient:", spin_half)
