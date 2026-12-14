"""Recover the small integer kernel from the shell, without a solver.

This is a reconstruction of the parameter choice. Only the Lean proof is
needed to certify the inequality. Python 3.10+, standard library.
"""
from math import comb

n = 8
# An exact match contributes two and each one-letter change contributes one.
mass = 2 + 2 * n
diagonal = 2**2 + 2 * n
# Two common neighbours at distance two force coefficient 2 for cancellation.
# At character weight j the two shell eigenvalues are the coefficients of
# z and z^2 in (1 + 2z)^(n-j) (1 - z)^j.
spectrum = []
for j in range(n + 1):
    a, b = n - j, j
    spectrum.append((2*a - b, 4*comb(a, 2) - 2*a*b + comb(b, 2)))

# The distance-one coefficient is free because such pairs are forbidden.
# For each candidate coefficient take the smallest admissible diagonal.
def needed(c):
    return max(-c*x - 2*y for x, y in spectrum)


k, c = min((needed(c), c) for c in range(-16, 17))
values = [k + c*x + 2*y for x, y in spectrum]
print("Mass and diagonal overlap:", mass, diagonal)
print("Kernel at distances 0, 1, 2:", k, c, 2)
print("Eigenvalues:", values)
# Sum (h-1)(h-2) >= 0 and insert the second-moment bound.
left = 3 * mass - (diagonal + k)
right = 2 * 3**n
assert left > 0 and min(values) >= 0
print(f"{left} M <= {right}, so M <= {right // left}")
