"""Rigorous lower sum for two interacting neutral pairs in the critical-layer amplitude."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt
from pathlib import Path
from runpy import run_path

import numpy as np


THRESHOLDS = tuple(F(x, 8) for x in range(9, 33)) + (F(9, 2), F(5), F(6), F(8))
WEIGHT_GRID = 10000


def dihedral_orbits(n):
    """Group the ordered cells of the first dipole under exact square symmetries."""
    cells = list(product(range(n), repeat=2))
    transforms = []
    for flip_x, flip_y, transpose in product((False, True), repeat=3):
        permutation = []
        for x, y in cells:
            xx, yy = (y, x) if transpose else (x, y)
            xx = n - 1 - xx if flip_x else xx
            yy = n - 1 - yy if flip_y else yy
            permutation.append(n * xx + yy)
        transforms.append(permutation)
    orbit = Counter(min((t[i], t[j]) for t in transforms)
                    for i in range(n * n) for j in range(n * n))
    assert sum(orbit.values()) == n**4
    return cells, orbit


def four_spin_gap(n):
    """Lower bound Z_2-I², the integral of the internal weights times cosh(X)-1."""
    cells, pairs = dihedral_orbits(n)
    coordinates = np.array(cells, dtype=np.int64)
    delta = abs(coordinates[:, None, :] - coordinates[None, :, :])
    low = (np.maximum(delta - 1, 0)**2).sum(axis=2)
    high = ((delta + 1)**2).sum(axis=2)
    cap = (n * WEIGHT_GRID)**4
    weight = np.zeros(int(high.max())**2 + 1, dtype=np.int64)
    # Internal squared distances are at most high/n². Down-round their product weight.
    products = {int(x) * int(y) for x in np.unique(high) for y in np.unique(high)}
    for d in products:
        s = isqrt(isqrt(cap // d))
        assert s**4 * d <= cap < (s + 1)**4 * d
        weight[d] = s
    sums = [0] * len(THRESHOLDS)
    max_product = int(high.max())**2
    # Only these array products and single-pair reductions use signed 64-bit integers.
    assert max_product * max(max(t.numerator, t.denominator)**4 for t in THRESHOLDS) < 2**63
    assert n**4 * int(weight.max()) < 2**63
    for (i, j), multiplicity in pairs.items():
        low_like = low[i, :, None] * low[j, None, :]
        high_unlike = high[i, None, :] * high[j, :, None]
        internal = weight[high[i, j] * high]
        for index, level in enumerate(THRESHOLDS):
            # exp(X) >= level follows from the fourth power of that inequality.
            hit = low_like * level.denominator**4 >= high_unlike * level.numerator**4
            sift = int(internal[hit].sum(dtype=np.int64))
            sums[index] += multiplicity * sift
    assert all(s >= t for s, t in zip(sums, sums[1:]))
    # Flipping the signs of the second dipole gives the opposite cross-ratio tail.
    result, prior = F(0), F(0)
    for level, total in zip(THRESHOLDS, sums):
        new = (level + 1 / level) / 2 - 1
        result += 2 * (new - prior) * total
        prior = new
    print("cells per axis, pair orbits, first and last weighted tail", n, len(pairs),
          sums[0], sums[-1], flush=True)
    return result / (n**8 * WEIGHT_GRID)


def direct_small_grid():
    """Recompute the lower sum with four explicit labels and both ratio directions."""
    n = 4
    cells = list(product(range(n), repeat=2))
    corners = [tuple((x + ax, y + ay) for ax, ay in product((0, 1), repeat=2))
               for x, y in cells]
    distance = {}
    for i, a in enumerate(corners):
        for j, b in enumerate(corners):
            distances = [(v - x)**2 + (w - y)**2 for v, w in a for x, y in b]
            distance[i, j] = min(distances), max(distances)
    levels = [(t**4, (t + 1/t) / 2 - 1) for t in reversed(THRESHOLDS)]
    result, nonzero = F(0), 0
    for i, j, k, l in product(range(n*n), repeat=4):
        lo1, hi1 = distance[i, k]
        lo2, hi2 = distance[j, l]
        lo3, hi3 = distance[i, l]
        lo4, hi4 = distance[j, k]
        bound = max(F(lo1 * lo2, hi3 * hi4), F(lo3 * lo4, hi1 * hi2))
        cost = next((v for power, v in levels if bound >= power), F(0))
        if cost:
            nonzero += 1
        w = isqrt(isqrt((n * WEIGHT_GRID)**4 // (distance[i, j][1] * distance[k, l][1])))
        result += w * cost
    result /= n**8 * WEIGHT_GRID
    assert result == four_spin_gap(n) == F(23723, 147456000) and nonzero == 312
    return result, nonzero


def main():
    root = Path(__file__).resolve().parents[3]
    old = run_path(str(root / "work/critical_slab_pressure_20261118/verify_amplitude_bounds.py"))
    q_low, _ = old["spin_constant"]()
    i_low, i_high = old["square_integral"]()
    small_sum, nonzero = direct_small_grid()
    print("independent 4×4 cell lower sum", small_sum, "positive labelled quadruples",
          nonzero, flush=True)
    gap = four_spin_gap(10)
    # A short directed rounding keeps the subsequent rational logarithm compact.
    gap_micro = (gap * 10**6) // 1
    assert F(gap_micro, 10**6) < gap
    gain = 1 + F(gap_micro, 10**6) / F(158447, 100000)**2
    assert i_high < F(158447, 100000)
    print("exact four-site lower sum", gap, flush=True)
    print("four-site excess floor(1e6 delta)", gap_micro, flush=True)
    partial = sum(F(52**n, factorial(n)**2) * gain**(n // 2) for n in range(20))
    # Only the lower truncated root comparison is needed.
    rounded = F((partial * 10**8) // 1, 10**8)
    ell, _ = old["log_bounds"](rounded)
    seventh = (q_low**2 * i_low / 104)**4 * ell**7
    grid = 10**6
    lo, hi = 740000, 850000
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if F(mid, grid)**7 < seventh:
            lo = mid
        else:
            hi = mid
    assert F(lo, grid)**7 < seventh <= F(hi, grid)**7
    print("certified new lower endpoint and next grid index", lo, hi, "scale", grid, flush=True)


if __name__ == "__main__":
    main()

